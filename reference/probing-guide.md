# Probing guide

How to get from a signal to a specific, pitchable problem. Every customer's programme is different, so these are patterns to adapt with the account's own facts, never lines to read out.

## What makes a question worth asking

1. **It could only be asked of this company.** Put the signal in it: the plant, the date, the acquisition. If it would work unchanged on a competitor, rewrite it.
2. **It asks how something happens now**, or about the last time it happened. "Walk me through the last one" beats "Do you have challenges with". People describe events accurately and opinions politely.
3. **It cannot be answered yes or no**, and does not contain our answer. "How do you use a CRM for this?" is a pitch with a question mark.
4. **The answer changes what we do.** If both answers lead to the same next step, drop it.
5. **One question at a time.** The follow-up waits for the answer.

Never ask what the brief already answers, "What are your pain points?", "What keeps you up at night?" or "What is your budget?".

## The order on a call

| Step | Finds out | Pattern |
|---|---|---|
| 1. How it works now | The real process, not the policy | "When <event> happened last time, what happened first, and who picked it up?" |
| 2. Where it breaks | A specific failure | "Where did that one get stuck?" |
| 3. What it costs | Size, in their units: days, people, rejected lots, blocked cash | "What did the team have to do to fix it?" "Who noticed first, you or the customer?" |
| 4. Why it is still there | Past attempts, politics, priorities | "What have you already tried, and what happened to it?" |
| 5. What changes if nothing is done | Urgency | "If this is the same when <their date> arrives, what happens?" |
| 6. How a decision gets made | Owner, route, competition | "The last time you fixed something like this, who had to agree?" |

Stop at step 3 if there is no cost. No cost, no project: say so and move to the next row. Let the customer give the number; never offer one.

**When the answer is vague:** ask for the last example. **When it is "we're fine":** ask what would have to change for it to stop being fine. **When it is "IT handles that":** ask who feels it first when it goes wrong.

## By capability

Pick the row for the capability in the solution map, then rewrite it with the account's facts.

"Pitch first" is a small, sensible first step. Offer it only after the strong answer, and only if `delivery-scope.md` covers it.

### Revenue and customer

| Capability | Ask first | Then dig | Strong answer | Walk away if | Pitch first |
|---|---|---|---|---|---|
| CRM and pipeline | How did you arrive at this month's sales forecast? | Which deals moved out last month, and when did you find out? | Built by calling people; surprises at month end | Forecast is trusted and reviewed weekly | One team's pipeline on agreed stages, reviewed weekly for a month |
| Distributor and dealer management | When a distributor runs short, how do you hear about it? | How long does a scheme claim take from submission to credit? | Hears by phone; claims are disputed or months old | Secondary sales already visible daily | One region: distributor stock and claims in one view |
| Field service | Take me through the last breakdown call, from phone to closed job | How often does someone go back a second time, and why? | Repeat visits, missing parts, paper closeout | Service is outsourced and measured | One product line from dispatch to closeout |
| CPQ and quoting | What happens between an RFQ arriving and the price going out? | When the drawing or material price changes, what has to be redone? | Several spreadsheets, one expert, late margin approval | Few quotes, standard price list | Rebuild one recent quote end to end and compare |
| Service and complaints | How did the last serious customer complaint reach you? | How do you know it will not come back? | Heard from the customer's senior person; no closure record | Complaint register is live and audited | One complaint register with owner and closure time |
| Loyalty | How long after a purchase does a member see the benefit? | Who stopped taking part last year, and how do you know? | Slow settlement, nobody tracks drop-off | No repeat-purchase behaviour to influence | Fix claim settlement for one segment |
| AI agents | Which request does your team answer the same way every day? | Who checks the answer today, and what happens when it is wrong? | High volume, clear rules, clean data, named checker | Data or ownership is unclear | Data and permissions clean-up first; no agent yet |

### Data and analytics

| Capability | Ask first | Then dig | Strong answer | Walk away if | Pitch first |
|---|---|---|---|---|---|
| Management reporting | Before the last monthly review, who prepared the numbers and how long did it take? | When two reports disagreed, which one won? | Days of manual work; arguments about whose number | Same-day numbers nobody disputes | Agree definitions for five numbers, then one report |
| Post-acquisition view | How do you see <acquired company>'s numbers beside yours today? | What do you still have to ask them for by email? | Separate systems, manual consolidation | Already on the group system | Item, customer and account master mapped for one unit |
| Single customer view | Which customers buy from more than one of your businesses? | Who would notice if one of them was unhappy with both? | Nobody can list them | Few shared customers | Match the top customers across two businesses |
| Demand forecasting | When a customer changes the schedule, how does it reach the shop floor? | What happened to stock and freight the last time it changed late? | Email or portal checked by hand; premium freight or excess stock | Schedules are firm or already automated | One customer's schedule changes tracked for a month |

### Infrastructure

| Capability | Ask first | Then dig | Strong answer | Walk away if | Pitch first |
|---|---|---|---|---|---|
| Cloud migration | What has to be replaced or renewed in your server room in the next year? | What cannot move, and why? | A dated renewal, support ending | Recent hardware, no trigger | Assessment of what should and should not move |
| ERP hosting | When the ERP slows down or stops, what stops with it? | How long was the last one, and what did you do meanwhile? | Dispatch or production stops; no workaround | Vendor-hosted with a kept service level | Review of the current setup against one real outage |
| Disaster recovery | When did you last restore a system from backup, as a test? | How long did it take, and how much work was lost? | Never tested, or nobody knows | Tested on a schedule with evidence | One timed restore of the most important system |
| Network across plants | For the last plant you opened, when did the network go live compared with production? | What was running on a phone hotspot or a spare line in the first weeks? | Late or improvised | Standard design, already contracted | A site blueprint, used on the next plant |
| Endpoint and devices | When someone leaves, what happens to their laptop and phone? | How many devices would you say you have, and where would that number come from? | No register, slow recovery | Managed and audited | Asset register, then one plant enrolled |

### Security

| Capability | Ask first | Then dig | Strong answer | Walk away if | Pitch first |
|---|---|---|---|---|---|
| Identity and access | How does someone at a new or acquired site get system access, and who removes it? | When was access last reviewed, and what did it find? | Requests by email; old accounts found, or no review | Regular reviews with evidence | One access review on the main systems |
| Email security | How do you confirm a supplier's change of bank details? | Has anyone tried to get past that? | Email alone is enough | Call-back rule is followed | Domain protection and a call-back rule |
| Endpoint detection | If a laptop started behaving oddly on a Saturday night, who would know? | What would they be able to do before Monday? | Nobody, or nothing | Watched round the clock | Coverage check, then the critical machines |
| Backup and recovery | If your files were locked tomorrow, which copy would you trust? | Who can delete that copy? | Same login controls both | Separate, protected and tested | Protected copy of one system and a restore drill |
| OT and plant floor | How does a machine supplier connect when a line needs support? | What else could they reach once connected? | Shared remote tool, flat network | Segmented, access is time-limited | Inventory and remote-access review for one line |
| Compliance | Which customer or regulator last asked for security evidence, and what did you send? | What did you have to put together from scratch? | A dated request, scrambled answer | No one is asking | Gap check against that one request |

Security questions can sound like an accusation. Ask about the process, never about an incident, and let the customer raise it.

## When the problem is outside what we sell

Ask the same way. Knowing it earns trust, and may explain why our row matters less than we think. Say plainly that it is not ours, and refer or leave it.
