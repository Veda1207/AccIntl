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
- **It does not include any data subscription, login or API key.** It uses web search on your own Claude plan. If you have connected your own company-data tool or CRM, it may use free, read-only lookups there. It asks before spending credits.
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

The exports need Python 3 with `openpyxl` and `python-docx`. The export command installs them if they are missing.

## Start

1. Open Claude Code in the folder where you want your briefs kept.
2. Run `/account-intel:setup` and upload or point to a file about your solutions. It shows you what it understood before saving.
3. Run `/account-intel:account-intel <company>`.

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

Claude processes what you upload under your own Claude account, and company names go into web searches.

## Samples

[`samples/`](samples/) shows a finished profile, brief, messages and Word pack. The companies, people, figures and sources in it are all made up.

## Evidence labels

| Label | Meaning |
|---|---|
| Observed | A named source says it. The cell carries the link and date |
| Hypothesis | Reasoning from observed facts. Never written as fact in a message |
| Not verified | No source found. A gap to close, not a blank |

**High** confidence needs a dated, observed, company-specific signal. **Medium** needs a company signal plus a reasoning step. **Low** is industry context, a weak signal, or no fit.

## Licence

[MIT](LICENSE)
