---
name: account-export
description: Exports an existing account brief to Excel, Word, or one Word file with everything in it, after asking which. Use when the user asks for an account brief as a file.
argument-hint: "<company name>"
---

# Account export

Company: the name the user gave with this request.

Paths starting `briefs/` or `account-intel-profile/` are in the user's current project folder, never in the plugin's own folder.

1. Find `briefs/<slug>/brief.md`. If there is none, say so, point to `/account-intel:account-intel <company>`, and stop.
2. **Ask "Excel, Word, or everything in one Word file (brief, messages and probing guide)?" and wait.** Always ask, even if Excel or Word seems implied. End the turn on the question. Build nothing before the answer, and never more than one. If the user has already asked for everything in one file, that is the answer: build the pack.
3. After the answer, load the `account-intel:brief-export` skill with the Skill tool and follow it.
