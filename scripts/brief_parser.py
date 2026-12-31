"""Reads brief.md. Shared by the checker and both export scripts."""
import re
import sys
from pathlib import Path

TABLES = [
    ("1. Company snapshot", ["Field", "Value", "Source", "As of"]),
    ("2. What's new", ["Date", "Event", "What it signals", "Source", "Observed or Hypothesis"]),
    ("3. Industry context", ["Pain point", "Why it exists", "Evidence", "Applies here?"]),
    ("4. Procurement and peer signals",
     ["Peer or competitor", "Signal observed", "Source", "Implication"]),
    ("5. Solution map",
     ["#", "Signal", "Business problem in their words", "Capability needed", "Stack options",
      "What we deliver in-house", "Partner needed?", "Owning persona", "Why now", "Confidence",
      "What to validate on the call"]),
    ("6. Stakeholder map", ["Name", "Title", "Likely priority", "Best channel", "Source"]),
    ("7. Discovery questions", ["#", "Question", "What a good answer tells me"]),
    ("8. Sources", ["#", "URL", "Publisher", "Date accessed", "Used for", "Access status"]),
]

# Allows one level of brackets inside a URL, which some Indian sites use.
LINK = re.compile(r"\[([^\]]+)\]\((https?://(?:[^\s()]|\([^\s()]*\))+)\)")
URL = re.compile(r"https?://[^\s<>|]+")


class BriefError(Exception):
    pass


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)]


def is_separator(cells):
    return all(re.fullmatch(r":?-+:?", c) for c in cells)


def parse(folder):
    """Returns {"company", "meta", "tables": {title: [row, ...]}, "headers": {title: [...]}}."""
    path = Path(folder) / "brief.md"
    if not path.is_file():
        raise BriefError(f"no brief at {path}")
    text = path.read_text(encoding="utf-8").replace("\u2019", "'")
    title = re.search(r"^# Account brief:\s*(.+)$", text, re.M)
    if not title:
        raise BriefError('missing the "# Account brief: <Company>" title')

    parts = re.split(r"^## +(.+?)\s*$", text, flags=re.M)
    meta = dict(re.findall(r"^- ([A-Za-z ]+):\s*(.+)$", parts[0], re.M))
    tables, headers = {}, {}
    for name, body in zip(parts[1::2], parts[2::2]):
        rows = [split_row(l) for l in body.splitlines() if l.strip().startswith("|")]
        if len(rows) > 1 and is_separator(rows[1]):
            headers[name] = rows[0]
            tables[name] = rows[2:]
    return {"company": title.group(1).strip(), "meta": meta,
            "tables": tables, "headers": headers, "order": parts[1::2]}


def load_for_export(folder):
    """Parses the brief, stopping with a readable message if its shape is wrong."""
    try:
        brief = parse(folder)
        for name, columns in TABLES:
            if brief["headers"].get(name) != columns:
                raise BriefError(f'table "{name}" is missing or has different columns')
            for i, row in enumerate(brief["tables"][name], 1):
                if len(row) != len(columns):
                    raise BriefError(f'table "{name}" row {i} has {len(row)} cells, '
                                     f"expected {len(columns)}")
        return brief
    except BriefError as error:
        sys.exit(f"ERROR {error}")


def output_path(folder, company, suffix, kind="brief"):
    safe = re.sub(r'[<>:"/\\|?*\x00-\x1f]', " ", company)
    return Path(folder) / f"{' '.join(safe.split())} account {kind}{suffix}"


def plain(cell):
    """Markdown cell to plain text, keeping bare citations such as S3."""
    cell = LINK.sub(r"\1", cell)
    cell = re.sub(r"<br\s*/?>", "\n", cell)
    return re.sub(r"\*\*(.+?)\*\*|`(.+?)`", lambda m: m.group(1) or m.group(2), cell)
