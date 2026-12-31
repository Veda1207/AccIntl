# Solution catalogue

A vendor-neutral reference for common business technology problems. It is not a list of what the user sells: that is in their own profile. If their offering is not here, work from the profile and the same rule, problem first.

Organised by capability, not product. Start from the signal, find the capability, then compare options. Option order means nothing.

**Before quoting a product name or a compliance date to a prospect, re-check it.** Entries below were checked on 31 December 2026 from the source named. Vendors rename and retire products often.

## Name and status checks

| Item | Status | Source |
|---|---|---|
| Salesforce Data Cloud | Renamed Data 360 in October 2025 | [Salesforce Ben](https://www.salesforceben.com/salesforce-data-cloud-renamed-to-data-360-as-part-of-agentforce-360/) (trade press) |
| Sales Cloud, Service Cloud, Revenue Cloud | Briefly "Agentforce Sales / Service / Revenue Management"; trade press reports the original names are back | [Salesforce Ben](https://www.salesforceben.com/salesforce-spring-27-confirms-the-end-of-agentforce-cloud-branding/) (trade press) |
| Salesforce CPQ | Not sold to new customers. Existing customers can renew. Never propose it to a new account; the successor is Revenue Cloud Advanced | [Salesforce](https://www.salesforce.com/sales/cpq/end-of-life/) |

## Always consider first: fix the process

Every row below has this option. Prefer it when ownership is unclear, the data is not trusted, or the current tool is simply not used. Software on an undefined process makes it harder to change. Recommending it costs a deal now and earns the next one.

## Revenue and customer

| Capability | Typical signal | Salesforce option | Microsoft option | Process or other option |
|---|---|---|---|---|
| CRM and pipeline | New sales head, new segment, acquisition with its own customer base | Sales Cloud | Dynamics 365 Sales | One agreed stage definition and weekly review on the current tool |
| Distributor and dealer management | New territories, channel expansion, scheme disputes | Sales Cloud with Experience Cloud | Dynamics 365 Sales with Power Pages | Clean the distributor master and scheme rules first; a specialist DMS |
| Field service | Installed base growing, warranty cost, service hiring | Field Service | Dynamics 365 Field Service | Standard job closeout and spares list |
| CPQ and quoting | RFQ volume, custom configurations, margin pressure | Revenue Cloud Advanced (not Salesforce CPQ) | Dynamics 365 Sales with a quoting add-on; Business Central for simple price lists | One costing template and approval limits |
| Service and complaint handling | Complaints, recalls, warranty claims, OEM quality scorecards | Service Cloud | Dynamics 365 Customer Service | One complaint register with owners and closure time |
| Loyalty | Repeat-purchase or influencer programmes (mechanics, dealers) | Loyalty Management | Dynamics 365 Customer Insights with a partner tool | Fix claim settlement time first |
| Finance and operations for smaller units | Subsidiary on spreadsheets or a legacy package | Not a Salesforce problem | Business Central | Bring the unit onto the group ERP |
| AI agents on any of the above | Only after data, permissions and exception handling are in order | Agentforce | Copilot Studio | Do nothing yet |

## Data and analytics

| Capability | Typical signal | Options |
|---|---|---|
| Management reporting | Listing, new investor, several plants or entities | Power BI; Tableau; agree metric definitions first |
| Post-acquisition consolidated view | Acquisition closed, several ERPs | Microsoft Fabric; Snowflake, BigQuery or Databricks; a shared chart of accounts first |
| Single customer view | Several business lines selling to the same customers | Data 360; Dynamics 365 Customer Insights; warehouse plus master data clean-up |
| Demand forecasting | Volatile schedules, inventory build-up | Fabric or a warehouse with a forecasting model; Dynamics 365 Supply Chain; better use of the planning module already owned |

## Infrastructure

| Capability | Typical signal | Options |
|---|---|---|
| Cloud migration | Hardware refresh, new geography, data-centre exit | Azure; AWS; Google Cloud; stay on-premises where latency or licensing decides it |
| ERP hosting | ERP upgrade, new plants, acquisition | Vendor-run cloud; Azure or AWS; colocation |
| Disaster recovery | Listing, audit remark, outage | Cloud DR; second site; tested restore of existing backups first |
| Network across plants and depots | New plant with a commissioning date | SD-WAN; MPLS with broadband backup; design it before the building is finished |
| Endpoint and device management | Headcount growth, shared shop-floor devices | Microsoft Intune; other UEM tools; asset register first |

## Security

| Capability | Typical signal | Options |
|---|---|---|
| Identity and access | Acquisition, joiners and leavers at scale, listing | Microsoft Entra ID; Okta; access review on the current directory |
| Email security | Vendor-payment fraud, many suppliers | Defender for Office 365; other gateways; DMARC and a call-back rule for bank changes |
| Endpoint detection | Audit remark, ransomware in the sector | Defender for Endpoint; CrowdStrike; SentinelOne |
| Backup and recovery | Single-site ERP, no tested restore | Immutable backup; cloud backup; restore drill |
| OT and plant-floor segmentation | New or automated lines, remote vendor access | Segmentation with industrial firewalls; OT monitoring; asset inventory first |

### Compliance drivers that move Indian buyers

Context, not legal advice. State the rule and its date; never threaten.

| Driver | What to know | Source |
|---|---|---|
| DPDP Act 2023 and DPDP Rules 2025 | Rules notified mid-November 2025 (sources differ, 13 or 14). Phased over about 18 months, so core duties, including breach notice to the Board and affected people, fall around May 2027. Confirm the date in the gazette | [PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf); [Baker Botts](https://ourtake.bakerbotts.com/post/102lund/india-notifies-final-rules-for-digital-data-protection-act) |
| CERT-In Directions, 28 April 2022 | Listed incidents reported within 6 hours of noticing; ICT logs kept 180 days. No later amendment was found or ruled out; check cert-in.org.in | [Linklaters](https://www.linklaters.com/en/insights/blogs/digilinks/2022/may/india-new-and-onerous-cyber-security-framework-and-breach-reporting-obligations) |
| ISO 27001 | Usually asked for by an OEM, export customer or enterprise buyer. An accredited body certifies | Cite the customer requirement, if found |
| TISAX | Often asked for by European vehicle makers | Cite the customer requirement, if found |
| RBI IT and outsourcing directions | NBFCs and lenders only | Cite the current direction from rbi.org.in |
| IRDAI information security guidelines | Insurers and intermediaries only | Cite the current guideline from irdai.gov.in |
| SEBI listing rules | Listed companies: disclosure, risk management, controls | Cite the current rule from sebi.gov.in |

## The user's own offerings

Read the user's offerings, trigger conditions and first buyers from `account-intel-profile/profile.md` in their project. Put an offering in "Stack options" only when its trigger condition is met by an observed signal, and keep at least one option from someone else, or a process fix, beside it.
