---
name: account-intel
description: Full sourced workup on one company - eight comparable tables covering snapshot, news, industry, peers, solution map, stakeholders, questions and sources. Use when the user names a company and wants an account brief.
argument-hint: "<company name>"
---

# Account brief

Company: the name the user gave with this request.

Paths starting `briefs/` or `account-intel-profile/` are in the user's current project folder, never in the plugin's own folder.

If no company was given, ask for one and stop.

If `account-intel-profile/profile.md` or `account-intel-profile/delivery-scope.md` is missing, say the plugin needs to know what they sell first, load the `account-intel:setup` skill with the Skill tool, follow it, and come back here once the profile is saved. Never invent an offering or use the files in the plugin's `samples` folder as the user's profile.

1. **Slug**: lower-case the common company name, drop legal suffixes (Ltd, Pvt, Limited), hyphenate. Look in `briefs/` for it, and for an obvious variant of the same company.
2. **Existing brief**: if `Generated` is under 30 days ago, do not re-run. Say how old it is, offer `/account-intel:account-refresh <company>`, and stop unless the user has already asked for a full re-run.
3. **Identify the entity** with one or two searches. If two unrelated companies match, ask.
4. **Research**, in two passes. Load the `account-intel:company-research` and `account-intel:industry-analysis` skills with the Skill tool first, and send independent searches together.
   - **The company**: snapshot fields, dated news with a separate look at the last 30 days, its own words about its problems, job postings, named leaders, and any tool the profile lists under "Connected tools that may be used".
   - **The industry**: sector size and direction, structural pain points, peers with a dated signal, government procurement, and rules that apply.

   Open the primary source whenever one exists: a filing beats an article about it. If a site refuses, try it once more at most, use the fallback in the source list, and record the status.
5. **Check the important claims yourself**: re-open or re-search every finding that will support a High or Medium row. Drop what you cannot find again.
6. **Load** the `account-intel:solution-mapping` skill with the Skill tool for tables 5 and 7. The table format is in the company-research skill.
7. **Write** `briefs/<slug>/brief.md` and `briefs/<slug>/sources.json`: an array of `{"id","url","publisher","published","date_accessed","used_for","access_status"}`, one per table 8 row. Never write inside the plugin's own folder: an update can replace it.
8. **Check**: read [self-check.md](../../reference/self-check.md) and work through every rule under "Brief" against the file you just wrote. Fix each failure before going on, by correcting the evidence or lowering the claim, never by inventing a source. Say `PASSED`, or `FAILED` with one line per failure, and do not print the tables until it passes.

9. **Print** the Notes and all eight tables as markdown, copied from the file without shortening cells. Build no Excel or Word file. Take nothing from the `samples` folder. End with what could not be verified and the next command, `/account-intel:account-outreach <company>`.

If the company cannot be found, still write the eight tables with `Not verified`, no solution rows above Low, and a plain statement of what was searched.
