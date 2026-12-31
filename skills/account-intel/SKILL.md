---
name: account-intel
description: Full sourced workup on one company - eight comparable tables covering snapshot, news, industry, peers, solution map, stakeholders, questions and sources. Use when the user names a company and wants an account brief.
argument-hint: "<company name>"
allowed-tools: WebSearch WebFetch Read Skill(account-intel:company-research) Skill(account-intel:solution-mapping) Skill(account-intel:setup) Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check.py" *)
---

# Account brief

Company: $ARGUMENTS

If no company was given, ask for one and stop.

If `${CLAUDE_PROJECT_DIR}/account-intel-profile/profile.md` or `${CLAUDE_PROJECT_DIR}/account-intel-profile/delivery-scope.md` is missing, say the plugin needs to know what they sell first, load the `account-intel:setup` skill with the Skill tool, follow it, and come back here once the profile is saved. Never invent an offering or use the files in the plugin's `samples` folder as the user's profile.

1. **Slug**: lower-case the common company name, drop legal suffixes (Ltd, Pvt, Limited), hyphenate. Look in `${CLAUDE_PROJECT_DIR}/briefs/` for it, and for an obvious variant of the same company.
2. **Existing brief**: if `Generated` is under 30 days ago, do not re-run. Say how old it is, offer `/account-intel:account-refresh <company>`, and stop unless the user has already asked for a full re-run.
3. **Identify the entity** with one or two searches, so both researchers work on the same company. If two unrelated companies match, ask.
4. **Research in parallel**: start both agents in the same message and wait for both.
   - `account-intel:company-researcher`: the company, its entity names, today's date, and any tool the profile lists under "Connected tools that may be used" (or "none").
   - `account-intel:industry-researcher`: the sub-sector, the company name, today's date.

   They return findings and write nothing. If one fails, do its work here and say so.
5. **Check the important claims yourself**: re-open or re-search every finding that will support a High or Medium row. Drop what you cannot find again.
6. **Load** with the Skill tool: the `account-intel:company-research` skill for the format and the `account-intel:solution-mapping` skill for table 5.
7. **Write** `${CLAUDE_PROJECT_DIR}/briefs/<slug>/brief.md` and `${CLAUDE_PROJECT_DIR}/briefs/<slug>/sources.json`: an array of `{"id","url","publisher","published","date_accessed","used_for","access_status"}`, one per table 8 row. Never write inside the plugin's own folder: an update can replace it.
8. **Check**: run the command below and fix every ERROR. Fix by correcting the evidence or lowering the claim, never by inventing a source.

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check.py" brief "${CLAUDE_PROJECT_DIR}/briefs/<slug>"
   ```

9. **Print** the Notes and all eight tables as markdown, copied from the file without shortening cells. Build no Excel or Word file. Take nothing from the `samples` folder. End with what could not be verified and the next command, `/account-intel:account-outreach <company>`.

If the company cannot be found, still write the eight tables with `Not verified`, no solution rows above Low, and a plain statement of what was searched.
