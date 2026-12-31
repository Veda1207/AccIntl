---
name: solution-mapping
description: Rules for turning account signals into the solution map in an account-intel brief, vendor-neutral, including "no clear fit". Used by the account-intel and account-refresh skills.
user-invocable: false
---

# Solution mapping

Read these first:

- [solution-catalogue.md](../../reference/solution-catalogue.md)
- `account-intel-profile/delivery-scope.md`
- `account-intel-profile/profile.md`
- [probing-guide.md](../../reference/probing-guide.md)

The `account-intel-profile/` folder is in the user's current project folder, not in the plugin.

## Order of work

1. List the account's most specific, best-evidenced problems from tables 2 and 3. Do this before opening the catalogue, so the offer does not choose the problem.
2. For each, name the capability needed.
3. Only then look for stack options and whether we deliver them.

## Rules

- **One row per signal**, not per product. Four to seven rows.
- **Cite the signal** as `T2-r1 (2026-11-04): <event>` or `T3-r2: <pain point>`. The date must match the cited row.
- **High** needs a dated, Observed table 2 row from the last 18 months that points directly at the problem. **Medium**: a real table 2 signal, with a reasoning step between it and the problem. **Low**: table 3 only, a weak signal, or no fit. A table 3 row is never above Low.
- **Problem in their words**: quote or closely paraphrase the company with a citation. Otherwise start with `Hypothesis:`.
- **If the company says the problem is under control**, quote that in the row and rate it Low. Its own filing beats an article about it.
- **"No clear fit, refer or skip" is a valid answer.** Write it in "What we deliver in-house" when nothing in delivery scope addresses the problem, and rate the row Low. Include the account's important problems we cannot solve; never drop them to make the map look better.
- **Do not default to the user's own offering, or to any one vendor.** Name it only where the capability is one it serves, and beside at least one alternative. Every row lists the process-first option when it is realistic.
- **Partner needed?** follows `delivery-scope.md`. Anything not listed there as in-house is not in-house: name the missing capability.
- **No invented numbers.** No ROI, payback or savings figure unless it has a public benchmark with a link, or is marked `Assumption to validate:`.
- **Effort** is small, medium or large, in the "What we deliver in-house" cell. Never a price.
- **Why now** states a date or event. If there is none, say so.
- **What to validate on the call** names the one fact that would kill the row.

## Discovery questions (table 7)

Exactly two per High or Medium row, built from the probing guide and rewritten with this account's facts.

- `a` finds out how it works now and where it breaks. `b` finds out what it costs, why it is still there, or what happens on their date.
- **Question** cell: `<question> Follow up: <the next question, once they answer>`. Open questions only, never one that starts Do, Is, Are, Have, Can or Will.
- **What a good answer tells me** cell: `Strong: <what you would hear if the problem is real>. Weak: <what kills the row>. Then pitch: <small first step we deliver, or refer or skip>.`
- At least one question per row names the account's own plant, date, product, unit or number.
- Do not ask about a `Sensitive` event, even indirectly by naming it.

## Before finishing

If every row fits something we sell, look again: the problems were probably chosen to match the offer. At least one row should be an honest Low or no fit. If none is, the evidence must really support that, and the Notes line says why.
