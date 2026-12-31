---
name: account-refresh
description: Re-runs only the news layer of an existing account brief and updates what depends on it. Use when a brief exists and the user wants the latest news.
argument-hint: "<company name>"
allowed-tools: WebSearch WebFetch Read Skill(account-intel:company-research) Skill(account-intel:solution-mapping) Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check.py" *)
---

# Account refresh

Company: $ARGUMENTS

1. Find `${CLAUDE_PROJECT_DIR}/briefs/<slug>/brief.md`. If there is none, point to `/account-intel:account-intel <company>` and stop.
2. Read the brief, and load the `account-intel:company-research` skill with the Skill tool. Note the `News refreshed` date.
3. Search only for company news, filings, leadership changes and job postings since that date. Leave the snapshot, industry and peer tables alone, unless new news contradicts a cell: then fix that cell and say so.
4. Update `brief.md`:
   - Table 2: add new rows, newest first. Keep old rows and flag any now over 18 months old.
   - Table 5: if `${CLAUDE_PROJECT_DIR}/account-intel-profile/profile.md` is missing, change only the citations here and point to `/account-intel:setup`. Rows moved, so correct every `T2-r` citation. Re-rate rows using the `account-intel:solution-mapping` skill. Add a row only for a new signal.
   - Table 7: two questions for each High or Medium row, by the table 7 rules in the solution-mapping skill.
   - Table 8 and `sources.json`: add the new sources.
   - Set `News refreshed` to today. Leave `Generated` as it is.
5. Run the checker and fix every ERROR:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check.py" brief "${CLAUDE_PROJECT_DIR}/briefs/<slug>"
   ```

6. Print table 2 and any changed solution rows, then say what changed. If nothing new was found, say that. If `outreach.md` exists and relies on a changed row, say it needs rewriting.
