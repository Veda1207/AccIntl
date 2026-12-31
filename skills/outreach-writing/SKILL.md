---
name: outreach-writing
description: Rules for the cold pitch, email, LinkedIn and WhatsApp messages written from an existing account-intel brief. Used by the account-outreach skill.
user-invocable: false
---

# Outreach writing

Read `account-intel-profile/profile.md` (signature, offerings), [personas.md](../../reference/personas.md) and [probing-guide.md](../../reference/probing-guide.md).

The `account-intel-profile/` folder is in the user's current project folder, not in the plugin.

## Choose the angle

- Use one solution-map row: the strongest High or Medium row that we can deliver. All five messages share it.
- A table 3 (Layer A) point never carries a message by itself.
- Never use an event marked `Sensitive`. If one is under 30 days old, write the messages, but put a timing warning at the top of the file.
- If no row is High or Medium, stop. Say the brief does not support outreach yet and what would change that.
- Choose the recipient from table 6, matching the row's owning persona. If nobody there matches, address the role and say so.

## Never

- State a hypothesis as fact. Ask it as a question instead.
- Invent a mutual connection, referral, earlier conversation or client.
- Name a client that is not listed under "Clients that may be named" in the profile, or claim a past result it does not state. Do not mention that they are missing.
- Fill in a phone, email or link that `profile.md` marks "Not supplied".
- Give an ROI, saving or price.
- Write alternatives. One version per message.

## The five pieces

1. **Cold pitch**: three or four sentences to say on a call. The signal, the business consequence, one probing question specific to them, the ask. Where the row is one we deliver, name the small first step from the probing guide as what the conversation would cover. Spoken English: short words, contractions, no clause a person would not say aloud.
2. **Email**: plain subject, no colon, emoji or curiosity gap. Open on the specific scenario, not a compliment or a mission statement. Under 120 words including signature. Exactly one ask: a 15 to 20 minute conversation or a short walkthrough. One verifiable claim about them. No attachments, no "hope this finds you well", no company introduction.
3. **LinkedIn connection note**: 300 characters at most. One line on why, no ask.
4. **LinkedIn message**: under 700 characters, one ask, a little warmer than the email, assumes they accepted.
5. **WhatsApp**: under 400 characters, plain text, no bold or bullets. The first line says who I am and where I got the number. If the source of the number is unknown, write `[where I got your number]` and tell the user to fill it in. Never invent it.

## File format

`briefs/<slug>/outreach.md`. The message goes alone in the first text block of each section, ready to copy; notes go outside it.

````markdown
# Outreach: <Company>

- To: <name, title, or role>
- Persona: <persona>
- Based on: solution map row <n>, <signal>
- Written: YYYY-MM-DD
- Warning: <timing or gap, or "None">

## Cold pitch
```text
...
```

## Email
```text
Subject: ...

...
```
<!-- Check: "<the claim>" - https://source-url, date -->

## LinkedIn connection note
```text
...
```
Characters: <count>

## LinkedIn message
```text
...
```
Characters: <count>

## WhatsApp
```text
...
```
Characters: <count>

Check you have a lawful basis to message this person. Unsolicited business WhatsApp to a personal number is a real risk under the DPDP Act, and it annoys people.
````

Counts come from actually counting each message exactly, never from estimating.
