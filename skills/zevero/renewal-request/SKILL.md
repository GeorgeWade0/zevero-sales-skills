---
name: renewal-request
description: >
  Turns a renewal into a complete, checked contract request and then into HubSpot line items, so renewals stop stalling in #renewals. Part 1 is for the renewal owner or delivery owner (no HubSpot access needed): describe the renewal in plain words, or share the last contract, a Pitch deck or a PDF, and get one standard request to post in the renewal thread. Part 2 is for Hemakshi or anyone with HubSpot: give it the thread and it adds the line items, dates, billing notes and auto-renewal to the renewal deal, ready to make the quote. Part 3 closes the deal correctly after signing. Use when someone says "renewal request", "get a renewal contract for X", "can I get a proposal for X's renewal", "build the renewal quote from this thread", "set up the renewal in HubSpot", "the renewal is signed", or shares a #renewals thread or renewal details.
---

# Renewal request

## Why this exists

Renewal contracts go through Hemakshi, and requests arrive in #renewals as free text ("2 years at £3,000/year, address to Andy…"). Details go missing and get chased in the thread, and some reach the invoice wrong (INV-0798 had to be reissued because the deal's Billing Notes were missed). Many renewal owners do not have HubSpot access, so they cannot check the current contract themselves.

This skill makes every request complete and in one format, and lets whoever has HubSpot set the deal up in a couple of minutes from that request. It follows the team's process in Notion ("🔁 Renewals Process", Sustainability Wiki). If the Notion page and this skill disagree, follow the Notion page and tell George.

## Pick the part

- The user describes a renewal, shares a contract or deck, or asks for a renewal contract → **Part 1**.
- The user shares a #renewals thread or a finished request and has HubSpot → **Part 2**.
- The user says a renewal is signed → **Part 3**.

If unclear, ask one question: "Are you requesting the contract, or setting it up in HubSpot?"

## Process rules (from the Renewals Process page)

- **Scope.** Platform renewals only. Consulting work, PCF, EPD, materiality assessments and B Corp support do not renew through this process. If the request includes them, say so and suggest a separate quote or deal for those items (for example, ESOS support quoted separately).
- **Renewal owner.** Annual contract value under £10k: the delivery owner (CS Account Owner). £10k and above: the sales deal owner. Use the annual value, not the multi-year total. Ben may reassign strategic accounts.
- **Price.** 5% uplift is standard. Above 5% needs a reason: scope has grown, a multi-year term, or underpriced at signature. Below 5% needs Ben's sign-off. Flag both in the request.
- **Auto-renewal.** Our standard terms auto-renew (Terms of Service, clause 15.2), and some clients negotiated out. Check the deal's **Auto Renewal** field.
  - Yes: the renewal owner sends the renewal notice email ("Renewal notice email" in Notion), and no call is needed. Our terms let us raise fees at renewal up to list price on 30 days' notice, so the uplift is a notice, not a negotiation.
  - No: set up a call first ("Renewal call guide" in Notion).
  - Blank: ask Hemakshi in the request.
- **Timing.** Request the contract 8 weeks out. Hemakshi posts it within 3 working days. It goes to the client 6 weeks out at the latest.
- **One thread per renewal** in #renewals. Post the request as a reply in that renewal's thread, never as a new message.

## Part 1. Build the request (renewal or delivery owner)

### 1. Gather what is known

Use whatever the user gives you: their own words, a previous contract or signed quote (PDF), a Pitch deck (Pitch connector), or a #renewals thread (Slack connector, `slack_read_thread`).

If the HubSpot connector works for this user, look up the renewal deal and the last closed-won deal for the company: `search_crm_objects`, objectType `DEAL`, with `query` set to the company name, properties `dealname, amount, hs_acv, pipeline, dealstage, contract_end_date, renewal_date, auto_renewal, billing_frequency, billing_notes__invoice_special_reques, zevero_plan, cs_account_owner, hubspot_owner_id, deal_currency_code`. Also read the line items on the last closed-won deal (objectType `LINE_ITEM`, `associatedWith` that deal) for products, prices and term. If the user has no HubSpot access, skip this step without comment and leave those fields for Hemakshi to confirm.

If several companies match (for example "ustwo" and "ustwo Games"), ask which one. Never guess.

### 2. Fill the request

Every request has these fields. Fill what you can, mark what you computed, and ask the user only for what is missing and needed:

| Field | Notes |
|---|---|
| Customer legal name | As it should appear on the contract. Ask the client if unknown. |
| HubSpot renewal deal | Name or link, if known. |
| Signer | Name, job title, email. The person who will e-sign. |
| Billing contact and PO | Who invoices go to, and any PO number. Put changes here (for example "invoices to accounts payable, not Jacob"). |
| Products | Use HubSpot product library names (Zevero Essential, Zevero Leading, Zevero Premium, and so on). Flag anything not in the library. |
| Current price | Annual, with currency, from the last contract. |
| New price | Default current + 5%. Show the uplift %. Flag if above 5% (give the reason) or below 5% (needs Ben). |
| Term | 12, 24 or 36 months. |
| Billing | Annually, upfront for the full term, or other. Anything unusual goes in Billing notes. |
| Start date | Default: the day after the current Contract End Date. |
| Free months | Number, if any. Blank means none. |
| New end date | Start + term + free months − 1 day. Show the sum. |
| Auto-renews | Yes, No or Unknown, and the next step that follows from it. |
| Renewal owner | From the £10k rule. |
| Billing notes | Anything finance must know before invoicing. |
| Not in this renewal | Add-ons or non-platform work to quote separately. |

### 3. Check it

Before showing the draft, check and flag:

- The dates add up, the start date is the day after the current end date, and the start date is not before any kick-off date mentioned in the thread. One past request said "start date 21 October" and "kick-off December". Ask which is the contract start.
- Uplift is 5%, or the exception is explained.
- The annual value matches the renewal owner named.
- Products match the library and are platform products.
- Currency is consistent (GBP, JPY, SGD, USD).
- Signer and billing contact have an email.

### 4. Show the draft, then post

Write the request in this format, in the thread's language. For a JP renewal, write it in Japanese and use the **en-ja-translator** skill for approved terms. Run **ai-tells** on it first.

```
:seedling: Renewal contract request: <Customer>
Deal: <HubSpot deal name or link>
Signer: <Name, title, email>
Billing contact / PO: <…>

Products: <Product> (<plan>)
Price: <current> → <new> per year (+<x>%)<, reason if not 5%>
Term: <n> months, billed <frequency>
Dates: <start> to <end><, includes n free months>
Auto-renews: <Yes / No / Unknown> → <renewal notice email / call first / please confirm>
Renewal owner: <name> (<under / over> £10k)
Billing notes: <…>
Quote separately: <…>
Open questions: <…>
```

Show the draft to the user and ask them to confirm. Post it as a reply in the renewal's thread in #renewals only after the user says yes, using `slack_send_message` with the thread's `thread_ts`. If the Slack connector is not available or they prefer to post it themselves, give them the text to copy.

## Part 2. Set up the renewal in HubSpot (Hemakshi or anyone with HubSpot)

### 1. Read the request

Read the thread (`slack_read_thread`) or the pasted request. If fields are missing, list them and draft a reply in the thread asking for them. Do not guess prices, dates or signers.

### 2. Find the deal and products

- Find the renewal deal in the right renewal pipeline (UK, JP, APAC / ANZ). If there is none, say so and stop. Renewal deals are created by the 12-week alert.
- Find each product in the library: `search_crm_objects`, objectType `PRODUCT`, `query` = product name. Use the product id. If a product is not in the library, stop and ask. Do not create products here.

### 3. Confirm, then write

Show one confirmation table (Object | Field | Current | New) covering:

- **Line items on the deal**, one per product:
  - `hs_product_id`
  - `quantity`
  - `price`: the new annual price
  - `hs_line_item_currency_code`
  - `recurringbillingfrequency`: `annually`, `per_six_months`, `quarterly` or `monthly`
  - `hs_recurring_billing_period`: `P12M`, `P24M` or `P36M`
  - `hs_recurring_billing_start_date`: the start date
- **Deal fields**:
  - `contract_end_date`: the new end date
  - `renewal_date`: if the team uses it for the same date
  - `auto_renewal`
  - `billing_frequency`
  - `billing_notes__invoice_special_reques`: add to existing notes, never overwrite
  - `cs_account_owner`: only if the request names a different delivery owner

Write only after the user approves, with `manage_crm_objects` (`createRequest` for line items associated to the deal, `updateRequest` for deal fields). Existing line items from last year: ask before removing any.

If free months apply, the line item term stays the paid term (for example `P12M`). The free months go in Comments to buyer and in the contract end date. The quote shows the paid term's dates on the product card, so Comments to buyer must state the free months and the final end date.

### 4. Draft the quote text

Give the user the text for the quote wizard:

- **Comments to buyer**: one or two plain sentences. For example: "Your renewal of Zevero Leading for 12 months from 5 February 2027, including 2 months free." Add a billing exception if there is one ("Invoiced in two halves, February and August").
- **Purchase terms**: only if the request has special terms.

### 5. Make the quote

The HubSpot connector cannot create quotes yet, so the user does this step. Tell them:

1. On the renewal deal, Quotes → Create quote.
2. Line items step: check the start date and term.
3. Template: **Proposal Template**, or the new web template once it is shown in quotes.
4. Paste Comments to buyer and Purchase terms, then publish.

Then draft a reply for the thread: "Contract ready: <quote link>. Price <new>, <start> to <end>, auto-renews <yes/no>." Post it only after the user says yes.

## Part 3. Signed

When the user says the renewal is signed:

1. Check the quote status is signed or accepted on the deal.
2. Confirm, then update the deal:
   - Deal stage: Closed Won in its renewal pipeline.
   - Amount: the new contract value.
   - `contract_end_date`: the new end date.
   - "Renewal Opportunity Identified?" set to Yes. Find the field with `search_properties` using that label (it ends with a question mark). If it cannot be found, tell the user to set it by hand.
   - Why both matter: the "Pixcell - Create a New Deal in Renewal Pipelines" workflow only creates next year's renewal deal when a Closed Won deal has "Renewal Opportunity Identified?" = Yes **and** a Contract End Date within 90 days. If either is missing, the renewal is never created.
3. Draft the thread reply: "Signed :white_check_mark: <value>, <start> to <end>." Post after the user says yes. Hemakshi updates the finance sheets and closes the thread.

## Facts to use

- Zevero PTE Ltd (Singapore, UEN 202235989D) issues invoices. Zevero Ltd (England and Wales, company number 13201438) collects payment into a UK bank account. Payment is due 30 days from the invoice date. Invoice questions go to accounts@zevero.earth.
- Never type bank account numbers into requests, quotes or HubSpot.
- Do not create, change or delete anything in HubSpot or Slack without the user's yes in this conversation.

## Example

Ed posts: "Can I please get a proposal for ustwo Games: 2 years at £3,000/year (CCF for 2026 and 2027), address to Andy Whatley."

Part 1 returns a draft that:
- Asks which "ustwo" company, because there are two.
- Asks Andy Whatley's job title and whether he signs.
- Asks whether the 2 years are billed annually or upfront.
- Notes £3,000 a year is under £10k, so Ed is the renewal owner.
- Shows the uplift against last year's price, and flags that a 2-year term can justify more than 5%.
- Gives the dates as the day after the current end date for 24 months.
- Asks Hemakshi to confirm auto-renewal if the field is blank.
