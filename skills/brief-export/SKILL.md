---
name: brief-export
description: How to build the Excel or Word export of an existing account-intel brief. Used by the account-export command after the user has chosen a format.
user-invocable: false
---

# Brief export

Only build after the user has chosen Excel, Word or the one-file pack. Build that one only.

Write the export yourself, from `brief.md` and `sources.json` in
`${CLAUDE_PROJECT_DIR}/briefs/<slug>`. Put the file in that same folder. Add no fact that
is not in `brief.md`: an export is a reformat, never a rewrite. Do not take anything from
the `samples` folder.

1. Read `brief.md` and `sources.json` in full. Parse the eight tables and the five
   `- Key: value` lines at the top. If a table is missing or its columns do not match the
   list in `${CLAUDE_PLUGIN_ROOT}/reference/self-check.md`, stop and tell the user to run the check first.

2. Check the libraries you need are there. If the import fails, build nothing and install
   nothing: tell the user the export needs `openpyxl` (Excel) or `python-docx` (Word),
   that the README says how to add them, and that `brief.md` is ready to use meanwhile.

3. Build the chosen format to the spec below, then reopen the finished file and read it
   back. Confirm every table is present with the right number of rows before you say the
   file exists. If the read-back fails, show the error and say no file was produced.

4. Report the path.

## Excel

One sheet per table, named `1 Snapshot`, `2 Whats new`, `3 Industry`, `4 Peers`,
`5 Solution map`, `6 Stakeholders`, `7 Questions`, `8 Sources`.

- Header row bold, frozen at `A2`, and an autofilter across the used range.
- Markdown links become live hyperlinks: the label is the cell text, blue and underlined,
  with the URL as the target. A bare URL links to itself.
- Wrap text on, top-aligned. Narrow columns: `#` 7, `Date` 13, `As of` 16,
  `Confidence` 13, `Date accessed` 15, `Observed or Hypothesis` 16, `Partner needed?` 22,
  `Field` 26, `Name` 24. Everything else 45.
- Confidence is written as text, not a number, so it filters cleanly.
- A first sheet, `Brief`, carries the company name and the five header lines.

## Word

A short narrative brief, not a dump of tables.

- Heading 1 for the company, Heading 2 per section.
- Tables 1, 2, 5 and 6 as Word tables with a header row; tables 3, 4 and 7 as prose or
  bullets, whichever reads better.
- Sources as endnotes, numbered to match the `S` numbers, with the publisher and the date
  accessed. If endnotes cannot be produced, use a numbered Sources section at the end and
  tell the user that is what you did.
- No colour beyond the default styles.

## Pack

Everything in one Word file, in this order: the five messages from `outreach.md`, the
discovery questions, the whole brief, then the probing guide from
`${CLAUDE_PLUGIN_ROOT}/reference/probing-guide.md`.

This one is for the user's own use, not for the customer. Say so when you report the path.
If `outreach.md` does not exist, build the rest and say which part is missing.
