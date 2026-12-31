---
name: account-outreach
description: Writes a cold pitch, email, LinkedIn note, LinkedIn message and WhatsApp from an existing account brief. Use when the user wants outreach for a company that already has a brief.
argument-hint: "<company name>"
---

# Account outreach

Company: the name the user gave with this request.

Paths starting `briefs/` or `account-intel-profile/` are in the user's current project folder, never in the plugin's own folder.

1. Find `briefs/<slug>/brief.md`. **If there is none, refuse**: say messages must come from a brief, point to `/account-intel:account-intel <company>`, and stop. Do not research or write anything.
   If there is a brief but no `account-intel-profile/profile.md`, point to `/account-intel:setup` and stop: messages need the user's signature and offerings.
2. If `News refreshed` is over 30 days ago, say so and suggest `/account-intel:account-refresh <company>` before sending.
3. Read the brief, and load the `account-intel:outreach-writing` skill with the Skill tool. Use only facts in the brief.
4. Write `briefs/<slug>/outreach.md`.
5. Check: read [self-check.md](../../reference/self-check.md) and work through every rule under "Outreach". Count the characters of each message, and the words of the email body, exactly, by computing the length of the saved text rather than estimating. Write the counts into the file, and fix every failure. Shorten by cutting words, never by dropping the source or the ask.

6. Print all five messages with their character counts, the source to check, the WhatsApp reminder, and anything left to fill in. Send nothing.
