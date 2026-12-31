# Self-check

The rules a brief or an outreach file must pass before it is shown. Check every rule
that applies, fix each failure, and re-check. Fix a failure by correcting the evidence
or lowering the claim, never by inventing a source.

A pass means the format and the citations hold together. It does not mean the sources
say what the brief claims: step 5 of the account-intel skill is what checks that.

Report the result as `PASSED` or `FAILED`, with one line per failure. If anything below
cannot be checked, say which rule and why, rather than passing it silently.

## Brief

### Shape

- The title line is `# Account brief: <Company>`.
- All eight tables are present, in this order, each as a `## ` heading with these exact
  column headers:

  | Table | Columns |
  |---|---|
  | 1. Company snapshot | Field, Value, Source, As of |
  | 2. What's new | Date, Event, What it signals, Source, Observed or Hypothesis |
  | 3. Industry context | Pain point, Why it exists, Evidence, Applies here? |
  | 4. Procurement and peer signals | Peer or competitor, Signal observed, Source, Implication |
  | 5. Solution map | #, Signal, Business problem in their words, Capability needed, Stack options, What we deliver in-house, Partner needed?, Owning persona, Why now, Confidence, What to validate on the call |
  | 6. Stakeholder map | Name, Title, Likely priority, Best channel, Source |
  | 7. Discovery questions | #, Question, What a good answer tells me |
  | 8. Sources | #, URL, Publisher, Date accessed, Used for, Access status |

- The top of the file has all five lines: `- Entity:`, `- Generated:`, `- News refreshed:`,
  `- Newest dated finding:`, `- Notes:`.
- Every row has exactly as many cells as its table has columns.
- No cell is blank or `-`, `N/A` or `TBD`. Write `Not verified` instead.
- Table 1 has exactly these rows, in this order: Legal name, HQ, Group or parent,
  Listed or unlisted, Revenue scale, Headcount, Business lines, Key markets,
  Named leadership with titles.

Stop here if any shape rule fails. The rules below assume the shape is sound.

### Every fact carries a link

In table 1 (Source), table 2 (Source), table 3 (Evidence), table 4 (Source) and
table 6 (Source):

- The evidence cell holds a markdown link or says `Not verified`.
- If the evidence cell says `Not verified`, the fact cell starts with `Not verified`
  too. A stated fact with an unverified source is a failure.

### Citations reconcile

- Table 8 rows are numbered `S1`, `S2`, `S3` … with no gaps and in order.
- Every table 8 row has a URL.
- Every table 8 `Access status` starts with one of: Read in full, Search snippet only,
  Pasted by user, Paywalled, Blocked, Unreachable.
- Every `[Sn](url)` cited anywhere in tables 1 to 7 points to the same URL that `Sn`
  carries in table 8.
- `sources.json` lists the same ids and URLs as table 8, in the same order.
- Warn for any `Sn` that is cited while its access status is Blocked or Unreachable.

### News

- Every table 2 date is `YYYY-MM-DD` or `YYYY-MM`, or the cell says `Not verified`.
- No event date is in the future.
- Rows run newest first.
- `Observed or Hypothesis` is exactly `Observed`, `Hypothesis` or `Not verified`.

### Solution map

- The `#` column runs 1, 2, 3 … matching the row's position.
- `Confidence` is exactly `High`, `Medium` or `Low`.
- `Signal` cites `T2-r<n> (YYYY-MM-DD)` or `T3-r<n>`, or says `Not verified`.
- Every cited row exists, and the date given for a `T2-r<n>` matches that row's date.
- **High** needs at least one cited table 2 row that is `Observed` and dated within the
  last 18 months.
- **Medium** needs at least one table 2 signal.
- A row whose `What we deliver in-house` says "no clear fit" is `Low`.
- Any cell with a number next to ROI, payback, save, saves or savings carries either a
  link or the words `Assumption to validate:`.
- Warn if no row is Low or no-fit: check the map was not built to suit the offer.

### Discovery questions

- For each High or Medium solution row `n`, table 7 has rows `na` and `nb`, in that
  order, and no others.
- Each question reads `<question>? Follow up: <question>?`.
- Neither part opens with Do, Does, Did, Is, Are, Was, Were, Have, Has, Can, Could,
  Will or Would.
- Each `What a good answer tells me` cell contains `Strong:`, `Weak:` and `Then pitch:`.

### Close

Print the confidence rating of each solution row, the number of sources, and how many
were not read.

## Outreach

`outreach.md` has exactly these `## ` sections, in this order, each holding its message
in a ```text fenced block: Cold pitch, Email, LinkedIn connection note, LinkedIn message,
WhatsApp.

### Length

Count characters of the fenced block, trimmed.

| Section | Limit |
|---|---|
| LinkedIn connection note | 300 characters |
| LinkedIn message | 699 characters |
| WhatsApp | 399 characters |

- Each of those three says `Characters: <count>` below its draft, matching the count.
- The email body, excluding the subject line, is under 120 words.
- Warn if the cold pitch is not 3 or 4 sentences.

### Form

- The email's first line starts `Subject: ` and the subject itself has no colon.
- The email has a `<!-- Check: ... https://... -->` source comment below the draft.
- No message contains "hope this finds you", "attached" or "attachment".
- The WhatsApp message has no bold and no bullets.
- Warn for every `[placeholder]` left in any message.
