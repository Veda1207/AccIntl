---
name: account-refresh
description: Re-runs only the news layer of an existing account brief and updates what depends on it. Use when a brief exists and the user wants the latest news.
argument-hint: "<company name>"
---

# Account refresh

Company: the name the user gave with this request.

Paths starting `briefs/` or `account-intel-profile/` are in the user's current project folder, never in the plugin's own folder.

1. Find `briefs/<slug>/brief.md`. If there is none, point to `/account-intel:account-intel <company>` and stop.
2. Read the brief, and load the `account-intel:company-research` skill with the Skill tool. Note the `News refreshed` date.
3. Search only for company news, filings, leadership changes and job postings since that date. Leave the snapshot, industry and peer tables alone, unless new news contradicts a cell: then fix that cell and say so.
4. Update `brief.md`:
   - Table 2: add new rows, newest first. Keep old rows and flag any now over 18 months old.
   - Table 5: if `account-intel-profile/profile.md` is missing, change only the citations here and point to `/account-intel:setup`. Rows moved, so correct every `T2-r` citation. Re-rate rows using the `account-intel:solution-mapping` skill. Add a row only for a new signal.
   - Table 7: two questions for each High or Medium row, by the table 7 rules in the solution-mapping skill.
   - Table 8 and `sources.json`: add the new sources.
   - Set `News refreshed` to today. Leave `Generated` as it is.
5. Check: read [self-check.md](../../reference/self-check.md) and work through every rule under "Brief" against the updated file. Pay particular attention to the citation rules, since the table 2 rows have moved. Fix each failure by correcting the evidence or lowering the claim, never by inventing a source.

6. Print table 2 and any changed solution rows, then say what changed. If nothing new was found, say that. If `outreach.md` exists and relies on a changed row, say it needs rewriting.
