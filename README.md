# Account Intel

A Claude Code plugin for people who sell to businesses. Give it a company name and it researches the account, works out which problems your offerings could help with, and drafts what to ask and say. You upload what you sell; nothing about any seller is built in.

It suits technology and services sellers, and its source list is strongest for companies in India.

## What it does

- **Learns your offerings** from a brochure, deck, service list or website you give it.
- **Researches one company** and writes a brief of eight tables: snapshot, news, industry, peers, solution map, stakeholders, questions and sources.
- **Shows its evidence.** Facts carry a link and a date. Reasoning is labelled `Hypothesis`. Gaps are labelled `Not verified`.
- **Says when nothing fits.** "No clear fit, refer or skip" is a normal answer.
- **Writes probing questions** for that account, with follow-ups, what a strong or weak answer sounds like, and a small first step to offer.
- **Drafts outreach:** a cold pitch, email, LinkedIn note, LinkedIn message and WhatsApp.
- **Exports** to Excel, Word, or one Word file with everything.

## What it does not do

- **It does not send anything.** Every message is a draft for you to check and send.
- **It does not include any data subscription, login or API key.** It uses web search on your own Claude plan. It leaves your other connected tools alone unless you name one during setup or ask for it. Then it uses free, read-only lookups, and asks before spending credits.
- **It does not find or guess** private phone numbers or email addresses.
- **It does not get past** logins, paywalls or blocked sites. It records that the source was not read.
- **It does not set prices** or promise ROI or savings.
- **It does not guarantee accuracy.** The built-in check covers format, citations and message length, not whether a source really says what the brief claims. Open the links before you quote anything.
- **It is not legal advice.** You are responsible for following the privacy and marketing rules that apply to you.

## Install

Needs Claude Code 2.1.292 or later.

```bash
claude plugin install account-intel --marketplace Veda1207/AccIntl
```

The exports need Python 3 and two Python packages, `openpyxl` and `python-docx`. The plugin never installs anything itself: add them the way you normally add Python packages.

### Two versions

The version above ships instructions only, which is what the plugin directory accepts. Claude
checks each brief against `reference/self-check.md` and writes the exports itself.

A second version on the `with-scripts` branch does the same checks with a Python script that
exits non-zero on failure, and builds the exports from fixed code. It is stricter and
repeatable, and it is not in the directory. Install one version or the other, not both. If
you already added this marketplace, remove it first with
`claude plugin marketplace remove veda1207-account-intel`, then:

```bash
claude plugin install account-intel --marketplace Veda1207/AccIntl@with-scripts
```

Briefs from either version are the same format, so you can move between them.

## Start

1. Open Claude Code in the folder where you want your briefs kept.
2. Run `/account-intel:setup` and upload or point to a file about your solutions. It shows you what it understood before saving.
3. Run `/account-intel:account-intel <company>`.

## Examples

```text
/account-intel:setup brochure.pdf
```

Reads your brochure, shows the offerings it found, asks what is missing, and saves after you confirm.

```text
/account-intel:account-intel Tata Consumer Products
```

Researches the company and prints the brief, with the problems worth raising and the ones you cannot help with.

```text
/account-intel:account-outreach Tata Consumer Products
```

Drafts five messages from that brief for you to check and send.

## Commands

| Command | What it does |
|---|---|
| `/account-intel:setup` | Records your offerings, what you deliver yourselves, and your signature |
| `/account-intel:account-intel <company>` | Full research brief |
| `/account-intel:account-outreach <company>` | Five draft messages from an existing brief. Refuses without one |
| `/account-intel:account-refresh <company>` | Updates only the news |
| `/account-intel:account-export <company>` | Asks which format, waits, builds that one |

## Where your information goes

Your profile is saved in `account-intel-profile/` and briefs in `briefs/`, both in the folder you run Claude Code from. They stay out of the plugin, so updates do not overwrite them. They can hold personal and customer information, so do not commit them to a public repository.

Claude processes what you upload under your own Claude account. The plugin has no server and collects nothing.

## What it runs and fetches

- **Web searches and page downloads** for the company, its industry and its peers. Company names, and names of leaders in public roles, go into those searches. Pages are opened from public sites such as the company website, stock exchanges, news and industry bodies, sometimes with `curl`.
- **Local file work only, no bundled code.** This version of the plugin ships instructions, not scripts. Claude checks each brief against `reference/self-check.md` and writes the Excel and Word exports itself at run time, using `openpyxl` or `python-docx` in your own environment. Nothing in the plugin makes a network call of its own.
- **Files it writes:** `account-intel-profile/` and `briefs/`, after you confirm the profile.
- **Your own connected tools:** none, unless you allow one by name.
- **Your uploads:** setup reads only the file, page or text you give it for that purpose, and keeps the summary in `account-intel-profile/` on your side.

Briefs name business leaders in their public roles, with the source. Delete the brief's folder to remove them.

## Samples

[`samples/`](samples/) shows a finished profile, brief and messages. The companies, people, figures and sources in it are all made up.

## Evidence labels

| Label | Meaning |
|---|---|
| Observed | A named source says it. The cell carries the link and date |
| Hypothesis | Reasoning from observed facts. Never written as fact in a message |
| Not verified | No source found. A gap to close, not a blank |

**High** confidence needs a dated, observed, company-specific signal. **Medium** needs a company signal plus a reasoning step. **Low** is industry context, a weak signal, or no fit.

## Troubleshooting

- **It asks what you sell every time:** the profile is kept per folder. Run Claude Code from the same folder, or run `/account-intel:setup` there.
- **Many sources say "Search snippet only" or "Blocked":** the site refused automated reading, or your network settings do not allow it. Open those links yourself.
- **An export fails:** check that Python 3, `openpyxl` and `python-docx` are installed.
- **The wrong company was researched:** run the command again with the full legal name and city.

## Support

Report a problem or a security concern in [GitHub issues](https://github.com/Veda1207/AccIntl/issues). Leave customer details and your own profile out of the report.

## Licence

[MIT](LICENSE)
