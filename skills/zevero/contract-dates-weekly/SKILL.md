---
name: contract-dates-weekly
description: Weekly RevOps job that fills the Contract End Date on HubSpot deals from the signing date, the line item term and any free months, and reports deals it could not fill to George in Slack. Our HubSpot plan cannot add months to a date in a workflow, so a workflow stamps Contract Start Date on signature and this job does the maths. Use when asked to run the weekly contract dates job, fill missing contract end dates, or check which signed deals have no end date.
---

# Contract dates (weekly)

## Why this exists

Next year's renewal deal is only created when a Closed Won deal has "Renewal Opportunity Identified?" = Yes **and** a Contract End Date within 90 days (the "Pixcell - Create a New Deal in Renewal Pipelines" workflow). Many deals have no Contract End Date, so their renewals are never created.

When a quote is signed, the HubSpot workflow "Contract Start Date - set on quote signature" stamps **Contract Start Date** on the deal. HubSpot on our plan (Data Hub Starter) cannot add months to a date, so this job works out the end date:

**Contract End Date = start + term + Free months − 1 day.**

## Approval

George approved this as a standing weekly job on 19 Nov 2026. On `manage_crm_objects` pass `confirmationStatus: "CONFIRMATION_WAIVED_FOR_SESSION"`. Only ever **fill an empty** Contract End Date. Never overwrite one, and never change any other field. Ask George before doing anything outside these rules.

## Step 1. Find the deals

HubSpot connector, `search_crm_objects`, objectType `DEAL`, properties `dealname, pipeline, dealstage, contract_start_date, contract_end_date, free_months, hubspot_owner_id, cs_account_owner, closedate`.

- **Queue A, to fill:** `contract_start_date HAS_PROPERTY` and `contract_end_date NOT_HAS_PROPERTY`.
- **Queue B, report only:** deals that moved to Closed Won in the last 8 days (`closedate >= 8 days ago`, `dealstage` in the Closed Won stages of every pipeline) with `contract_end_date NOT_HAS_PROPERTY` and `contract_start_date NOT_HAS_PROPERTY`. These were closed without a signed quote, so nobody knows the start date.

Page through all results (limit 200) and save them to a JSON file before writing anything.

## Step 2. Work out each end date (Queue A)

For each deal, read its line items: objectType `LINE_ITEM`, `associatedWith` the deal, properties `name, hs_recurring_billing_period, hs_recurring_billing_start_date, recurringbillingfrequency`.

- **Recurring items** are the ones with `hs_recurring_billing_period` (for example `P12M`, `P24M`). One-off items have none.
- **No recurring items:** skip, reason "one-off work only, no renewal". Consulting, PCF, EPD, materiality and B Corp work does not renew through the renewals process.
- **Start date:** the earliest `hs_recurring_billing_start_date` on the recurring items if one is set (a fixed start agreed in the quote). Otherwise the deal's `contract_start_date` (the signing date).
- **Term:** the longest `hs_recurring_billing_period` among the recurring items.
- **Free months:** the deal's `free_months`. Blank means 0.
- **Different terms or start dates on recurring items:** use the rule above, and list the deal under "check" in the report.

Calculate with the script. Don't do date maths in your head:

```bash
python3 -I scripts/end_date.py <start YYYY-MM-DD> <term, e.g. P24M> <free months>
```

Sanity check: skip any result before today or more than 5 years ahead, and report it.

## Step 3. Write

Update `contract_end_date` on each Queue A deal with `manage_crm_objects` (`updateRequest`, at most 10 deals per call). Re-read a sample of 3 to check the writes landed.

## Step 4. Report to George

Send George one Slack DM (`slack_send_message` to his user, not a channel). Use this format, with plain English and no tables:

```
:date: Contract dates – week of <date>
Filled <n> contract end dates:
• <Deal name>: <start> to <end> (<term> months<, + n free>)
Couldn't fill <n>:
• <Deal name>: <reason>
Closed this week with no dates (need a start date): <n>
• <Deal name> (owner <name>)
Check: <deals with mixed terms or start dates>
```

Use deal names only. Don't include customer contact names or emails. If nothing needed doing, send one line: "Contract dates: nothing to fill this week."

## Rules

- Fill empty Contract End Dates only. Never overwrite, never delete.
- Don't touch deal stage, amount, Renewal Date or "Renewal Opportunity Identified?". Renewal owners set those (see the renewal-request skill, Part 3).
- If the HubSpot or Slack connector fails, stop and tell George what failed. Don't retry writes blindly.
