"""Checks a brief or an outreach file against the plugin's rules.

Usage: check.py brief|outreach briefs/<slug>
Exits 1 if there is any ERROR. A pass means the format and citations hold together,
not that the sources say what the brief claims.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

from brief_parser import LINK, TABLES, URL, BriefError, parse

SNAPSHOT = ["Legal name", "HQ", "Group or parent", "Listed or unlisted", "Revenue scale",
            "Headcount", "Business lines", "Key markets", "Named leadership with titles"]
ACCESS = ["Read in full", "Search snippet only", "Pasted by user", "Paywalled", "Blocked",
          "Unreachable"]
NOT_VERIFIED = "not verified"
errors, warnings = [], []


def unverified(cell):
    return NOT_VERIFIED in cell.lower()


def parse_date(text):
    match = re.search(r"(\d{4})-(\d{2})(?:-(\d{2}))?", text)
    if not match:
        return None
    try:
        return date(int(match[1]), int(match[2]), int(match[3] or 1))
    except ValueError:
        return None


def check_brief(folder):
    brief = parse(folder)
    tables = brief["tables"]
    names = [n for n, _ in TABLES]
    if [n for n in brief["order"] if n in names] != names:
        errors.append("the eight tables are not all present in order")
    for key in ("Entity", "Generated", "News refreshed", "Newest dated finding", "Notes"):
        if key not in brief["meta"]:
            errors.append(f'missing "- {key}:" line at the top')

    for name, columns in TABLES:
        if name not in tables:
            errors.append(f"{name}: table missing")
            continue
        if brief["headers"][name] != columns:
            errors.append(f"{name}: columns are {brief['headers'][name]}, expected {columns}")
        for i, row in enumerate(tables[name], 1):
            if len(row) != len(columns):
                errors.append(f"{name} row {i}: {len(row)} cells, expected {len(columns)}")
            for column, cell in zip(columns, row):
                if not cell or cell in ("-", "\u2013", "\u2014", "N/A", "TBD"):
                    errors.append(f'{name} row {i}: "{column}" is blank; write "Not verified"')
    if errors:
        return  # the checks below rely on a sound shape

    snapshot, news, industry, peers, solutions, people, questions, sources = (
        tables[n] for n in names)

    if [r[0] for r in snapshot] != SNAPSHOT:
        errors.append(f"1. Company snapshot: rows must be exactly {SNAPSHOT}")

    # Every fact needs a link in its evidence cell.
    for name, rows, fact, source in (("1. Company snapshot", snapshot, 1, 2),
                                     ("2. What's new", news, 1, 3),
                                     ("3. Industry context", industry, 0, 2),
                                     ("4. Procurement and peer signals", peers, 1, 2),
                                     ("6. Stakeholder map", people, 0, 4)):
        for i, row in enumerate(rows, 1):
            if not LINK.search(row[source]) and not unverified(row[source]):
                errors.append(f"{name} row {i}: source has neither a link nor Not verified")
            if not LINK.search(row[source]) and not row[fact].lower().startswith(NOT_VERIFIED):
                errors.append(f"{name} row {i}: states a fact but its source is Not verified")

    # Citations must agree with the Sources table.
    urls = {}
    for i, row in enumerate(sources, 1):
        if row[0] != f"S{i}":
            errors.append(f"8. Sources row {i}: number is {row[0]}, expected S{i}")
        found = LINK.search(row[1])
        bare = URL.search(row[1])
        urls[row[0]] = found[2] if found else bare[0] if bare else None
        if not urls[row[0]]:
            errors.append(f"8. Sources {row[0]}: no URL")
        if not any(row[5].startswith(a) for a in ACCESS):
            errors.append(f"8. Sources {row[0]}: access status must start with one of {ACCESS}")
    cited = set()
    for name in names[:-1]:
        for i, row in enumerate(tables[name], 1):
            for label, url in LINK.findall(" ".join(row)):
                cited.add(label)
                if urls.get(label) != url:
                    errors.append(f"{name} row {i}: {label} does not match its URL in table 8")
    blocked = {r[0] for r in sources if r[5].startswith(("Blocked", "Unreachable"))}
    for label in sorted(cited & blocked):
        warnings.append(f"{label} is cited but its access status says it was not read")

    try:
        listed = json.loads((Path(folder) / "sources.json").read_text(encoding="utf-8"))
        if [(s["id"], s["url"]) for s in listed] != list(urls.items()):
            errors.append("sources.json does not match table 8")
    except FileNotFoundError:
        errors.append("sources.json is missing")
    except (ValueError, KeyError, TypeError) as error:
        errors.append(f"sources.json is not in the expected format: {error!r}")

    # News order, labels and age.
    dates = [parse_date(r[0]) for r in news]
    today = date.today()
    for i, (row, day) in enumerate(zip(news, dates), 1):
        if not day and not unverified(row[0]):
            errors.append(f"2. What's new row {i}: date must be YYYY-MM-DD or YYYY-MM")
        if day and day > today:
            errors.append(f"2. What's new row {i}: event date is in the future")
        if row[4] not in ("Observed", "Hypothesis", "Not verified"):
            errors.append(f"2. What's new row {i}: label must be Observed or Hypothesis")
    known = [d for d in dates if d]
    if known != sorted(known, reverse=True):
        errors.append("2. What's new: rows are not newest first")

    # Solution map.
    rated = {}
    for i, row in enumerate(solutions, 1):
        where = f"5. Solution map row {i}"
        if row[0] != str(i):
            errors.append(f"{where}: # must be {i}")
        rating = row[9]
        rated[str(i)] = rating
        if rating not in ("High", "Medium", "Low"):
            errors.append(f"{where}: Confidence must be exactly High, Medium or Low")
        refs = re.findall(r"T([23])-r(\d+)(?:\s*\((\d{4}-\d{2}(?:-\d{2})?)\))?", row[1])
        if not refs and not unverified(row[1]):
            errors.append(f"{where}: Signal must cite T2-r<n> (date) or T3-r<n>")
        strong = False
        for table, number, day in refs:
            target = news if table == "2" else industry
            n = int(number)
            if not 1 <= n <= len(target):
                errors.append(f"{where}: T{table}-r{n} does not exist")
            elif table == "2":
                if day != news[n - 1][0]:
                    errors.append(f"{where}: T2-r{n} is dated {news[n - 1][0]}, cited as {day}")
                when = dates[n - 1]
                strong |= bool(news[n - 1][4] == "Observed" and when
                               and (today - when).days <= 548)
        if rating == "High" and not strong:
            errors.append(f"{where}: High needs an Observed table 2 row from the last 18 months")
        if rating == "Medium" and not any(t == "2" for t, _, _ in refs):
            errors.append(f"{where}: Medium needs a table 2 signal")
        if "no clear fit" in row[5].lower() and rating != "Low":
            errors.append(f"{where}: a no-fit row must be Low")
        for column, cell in zip(TABLES[4][1], row):
            if re.search(r"\b(ROI|payback|saves?|savings?)\b", cell, re.I) and re.search(r"\d", cell) \
                    and "assumption to validate" not in cell.lower() and not LINK.search(cell):
                errors.append(f'{where}: "{column}" has a value claim with no link or '
                              '"Assumption to validate:"')
    if solutions and "Low" not in rated.values():
        warnings.append("no solution row is Low or no fit; check the map was not built to suit the offer")

    expected = [f"{n}{letter}" for n, r in rated.items() if r in ("High", "Medium")
                for letter in "ab"]
    actual = [r[0] for r in questions]
    if expected and actual != expected:
        errors.append(f"7. Discovery questions: numbers are {actual}, expected {expected}")
    if expected:
        for number, question, answer in questions:
            where = f"7. Discovery questions {number}"
            if not re.search(r"\?\s+Follow up: .+\?", question):
                errors.append(f'{where}: write "<question>? Follow up: <question>?"')
            for part in re.split(r"Follow up:", question):
                if re.match(r"\s*(Do|Does|Did|Is|Are|Was|Were|Have|Has|Can|Could|Will|Would)\b", part):
                    errors.append(f"{where}: starts as a yes or no question: {part.strip()[:50]}")
            if not re.search(r"Strong: .+Weak: .+Then pitch: .+", answer):
                errors.append(f'{where}: answer needs "Strong:", "Weak:" and "Then pitch:"')
    print(f"Confidence: {rated}. Sources: {len(sources)}, not read: {len(blocked)}.")


def check_outreach(folder):
    text = (Path(folder) / "outreach.md").read_text(encoding="utf-8")
    parts = re.split(r"^## +(.+?)\s*$", text, flags=re.M)
    messages, notes = {}, {}
    for name, body in zip(parts[1::2], parts[2::2]):
        block = re.search(r"```text\n(.*?)\n```", body, re.S)
        if block:
            messages[name] = block[1].strip()
            notes[name] = body[block.end():]
    limits = {"Cold pitch": None, "Email": None, "LinkedIn connection note": 300,
              "LinkedIn message": 699, "WhatsApp": 399}
    if list(messages) != list(limits):
        errors.append(f"sections are {list(messages)}, expected {list(limits)}")
        return
    for name, limit in limits.items():
        count = len(messages[name])
        if limit:
            print(f"{name}: {count} characters (limit {limit})")
            if count > limit:
                errors.append(f"{name}: {count} characters, limit {limit}")
            if not re.search(rf"Characters: {count}\b", notes[name]):
                errors.append(f'{name}: the file must say "Characters: {count}"')
        for placeholder in re.findall(r"\[[^\]]+\]", messages[name]):
            warnings.append(f"{name}: still to fill in: {placeholder}")

    sentences = len(re.findall(r"[.?!](?:\s|$)", messages["Cold pitch"]))
    if sentences not in (3, 4):
        warnings.append(f"Cold pitch: looks like {sentences} sentences, expected 3 or 4")

    subject, _, body = messages["Email"].partition("\n")
    words = len(body.split())
    print(f"Email: {words} words (limit 119)")
    if words >= 120:
        errors.append(f"Email: {words} words, must be under 120")
    if not subject.startswith("Subject: "):
        errors.append('Email: first line must start "Subject: "')
    elif ":" in subject[9:]:
        errors.append("Email: the subject has a colon")
    if not re.search(r"<!-- Check:.*https?://", notes["Email"], re.S):
        errors.append("Email: no source comment below the draft")
    for name, message in messages.items():
        for phrase in ("hope this finds you", "attached", "attachment"):
            if phrase in message.lower():
                errors.append(f'{name}: contains "{phrase}"')
    if re.search(r"^\s*[-*\u2022]|\*\w", messages["WhatsApp"], re.M):
        errors.append("WhatsApp: remove bold or bullets")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("brief", "outreach"):
        sys.exit(__doc__)
    try:
        (check_brief if sys.argv[1] == "brief" else check_outreach)(sys.argv[2])
    except (BriefError, FileNotFoundError) as error:
        errors.append(str(error))
    for line in warnings:
        print("WARNING", line)
    for line in errors:
        print("ERROR", line)
    print("FAILED" if errors else "PASSED")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
