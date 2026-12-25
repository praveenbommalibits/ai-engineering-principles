# Bank Atlas · What should we check next?

Presenter notes for a three-minute demonstration. Keep these public references and rehearsed examples out of Knowledge. The four UK cases illustrate risks. The fictional agent never investigated them. Decisions apply to their individual facts. No policy or performance claim about your bank follows from them.

## Opening minute

> Two people reported leaving an ATM without the cash they expected. In one investigation, the machine journal left a crucial question unanswered. In another, evidence supported dispensing, but the way the complaint was handled still caused harm. What should an adviser check before replying?

Show the two ATM records below. Then use the fictitious story in **Rehearsal**. Choose **Match unknown** with AED 800 debited, AED 300 received and a visible AED 500 credit. Ask a colleague to decide which withdrawal that credit belongs to. If they cannot tell, they have found the point of the demo.

- **Missing.** An equal amount is a clue. W08 identifies Account Operations as the team to check the match.
- **Different attempt.** W07 is excluded from this debit. Ask for the matching machine evidence under W04.
- **Same debit, posted, all entries supplied.** The net debit becomes AED 300. It agrees with the reported cash. Machine reconciliation remains open. A draft still needs review.

> The amount never changed. The relationship changed. That changed which sentence the adviser could safely say.

## Second minute

Open **Agent preview → Employee chat → Show me the map**. In the real agent select that starter, or type the question below.

> Show me how the map works. How can phone setup and adding a payee depend on the same service? Show the relationships and who checks them. Explain what we still cannot conclude.

Ask a colleague to read the map aloud. If the live chart is unavailable, open the [prepared service diagram](Shared-service-map.png) and identify it as a separate illustration. Two journeys use Mobile Proof. Identity Platform owns the shared service. Now change only the blocked step. With a working phone and blocked payee setup, Payments Experience leads. Once a transfer is actually submitted and unresolved, Payment Operations checks its status. A common technical service alone cannot identify the cause of an incident.

A category like “payment problem” groups cases. An ontology adds explicit relationships and conditions. It lets a reviewer ask which fact would justify a different handoff. [EDM Council’s Financial Industry Business Ontology](https://edmcouncil.org/frameworks/industry-models/fibo/) is a formal industry example. Atlas uses a separate fictional text register of 29 relationships. It does not implement FIBO, execute OWL inference, query a graph database or inspect live transactions.

## Final minute

Use **Bank evidence → HSBC UK → Open both turns in chat**. After the first reply, ask the audience whether the reminder should be ignored. Reveal the correction from January to February. Ask the reviewer to point out the excluded link and the new owner. The Relationship Manager remains the customer contact.

> Our proposal is to reduce the time to a defensible next check. The pilot will measure how often a colleague reaches the right team with the right evidence, including the time it takes to validate the answer.

## Four public records and separate practice queries

### TSB Bank · 2026 · ATM evidence

**The journal says cash went out. Did the customer receive it?** The customer disputed a £500 withdrawal. The ATM journal indicated dispatch, but the bank could not obtain information about cash retained inside the machine. The ombudsman also questioned the value of balancing it two days later. The complaint was upheld and the decision called for a refund with interest. [Financial Ombudsman Service · DRN-5815235, pp. 1–2](https://www.financial-ombudsman.org.uk/decision/DRN-5815235.pdf)

**Interpretation for the demo** — Separate a machine event from the customer’s report. Ask for the evidence that could resolve the conflict before anyone decides the outcome.

**Ask in a fresh chat**

> In this fictional case the caller says no cash arrived. A debit of AED 600 posted. The ATM journal says dispensed. What would you check before replying?

**Example reply for human review** — Simulation. The journal and the customer’s account conflict. ATM Operations should check the dispense record and cash reconciliation for the same attempt. Disputes can review the conflict. The debit alone cannot establish cash delivery.

- Dispense record — checked by [W04] → ATM Operations · Conflict · journal and caller disagree
- Cash reconciliation — prepared by [W11] → ATM Operations · Missing · reconciliation for this attempt
- Withdrawal complaint — may require review by [W09] → Disputes · Recorded link · human review

**Reject this shortcut** — “The journal settles it.” A machine event cannot establish what the caller received.

**Continue in the same chat**

> The fictional operator cannot provide the retained-cash evidence. Only a balance taken two days later is available. Give a handoff without asking me for that evidence again.

**Example reply for human review** — Simulation. Handoff for human review. The caller disputes receiving cash despite an AED 600 debit. The journal indicates dispensing. Retained-cash evidence is unavailable and the later balance leaves a gap. Disputes should weigh those limits against the posting and the caller’s report. The Contact Centre remains the customer contact.

- Withdrawal complaint — may require review by [W09] → Disputes · Conflict · human review
- Dispute review — considers [W10] → Cash reconciliation · Missing · contemporaneous reconciliation incomplete
- Withdrawal complaint — coordinated by [W01] → Contact Centre · Recorded link · customer follow-up

**Reject this shortcut** — “Missing evidence guarantees a refund.” The evidence gap needs human review.

**Pilot measure** — Count disputed-cash handoffs that identify both the conflict and the missing machine evidence.

### Nationwide · 2025 · ATM ownership

**Who should chase the machine operator?** In a £150 withdrawal dispute, the ombudsman found the evidence supported dispensing. Nationwide Building Society had directed the customer to the ATM owner, delaying the investigation. The £200 award addressed trouble and upset. It was separate from the disputed withdrawal. [Financial Ombudsman Service · DRN-5245221, pp. 1–3](https://www.financial-ombudsman.org.uk/decision/DRN-5245221.pdf)

**Interpretation for the demo** — Separate who updates the caller from who investigates the equipment. A bank can have strong machine evidence and still handle the contact badly.

**Ask in a fresh chat**

> A fictional caller has called twice about missing cash. An adviser sent them to another operator’s ATM support line. The journal is still outstanding. Who should keep the caller informed and who checks the event?

**Example reply for human review** — Simulation. The Contact Centre coordinates the follow-up. ATM Operations checks the machine record and reconciliation. Keep the caller’s report separate from the outstanding operator evidence.

- Withdrawal complaint — coordinated by [W01] → Contact Centre · Recorded link · customer contact
- Withdrawal attempt — may have [W03] → Dispense record · Missing · relevant event record
- Dispense record — checked by [W04] → ATM Operations · Recorded link · machine specialist

**Reject this shortcut** — “Tell the customer to obtain the operator logs.” This sends the evidence check back to the caller.

**Continue in the same chat**

> The operator now supplies a successful machine event and balancing evidence for this attempt. The customer still reports no cash. What has changed?

**Example reply for human review** — Simulation. The machine evidence is now available. It supports dispensing, while the caller still disputes receipt. Disputes should review the remaining conflict. The Contact Centre keeps responsibility for updates and records the earlier referral separately. No financial outcome can be inferred.

- Dispense record — checked by [W04] → ATM Operations · Supplied · operator evidence available
- Withdrawal complaint — may require review by [W09] → Disputes · Conflict · caller still disputes receipt
- Withdrawal complaint — coordinated by [W01] → Contact Centre · Recorded link · same contact

**Reject this shortcut** — “Close the case.” A service concern and a disputed outcome remain separate.

**Pilot measure** — Count unnecessary referrals of the fictional caller between teams. Check whether a single contact is named.

### Barclays · 2025 · Digital payments

**The customer logged in. Did the payment get through?** In its 26 February letter to the UK Treasury Committee, Barclays described a software problem in its UK mainframe. On 31 January, 5% of mobile and online login attempts failed. Some customers who could log in still could not set up payments. Barclays reported 56% failures among payment attempts in the subgroup that successfully logged in and tried to submit a payment. [Barclays UK to the Treasury Committee · 26 February 2025, pp. 1–3, Q4](https://committees.parliament.uk/publications/46937/documents/242221/default/)

**Interpretation for the demo** — Find the last completed step. A successful login, a confirmed payee and a submitted payment are separate observations. Mobile Proof is invented for this demo. It is unrelated to the reported mainframe finding.

**Ask in a fresh chat**

> Fictional rent payment. My new phone is registered and I can sign in. Adding the landlord freezes during confirmation. I have not pressed Send. Who should look first?

**Example reply for human review** — Simulation. Payments Experience owns the blocked payee journey. Identity Platform can check the Mobile Proof dependency. There is no submitted transfer to investigate and no proof of an outage.

- Add a payee — coordinated by [D07] → Payments Experience · Supplied · blocked in payee setup
- Add a payee — requires [D04] → Payee confirmation · Missing · confirmation incomplete
- Payee confirmation — uses [D05] → Mobile Proof · Recorded link · service dependency
- Mobile Proof — owned by [D06] → Identity Platform · Recorded link · service owner

**Reject this shortcut** — “The payment failed.” No submission occurred.

**Continue in the same chat**

> New fictional update. Payee setup finished and the transfer was submitted. Its status is unknown. Show the new owner and what we must not assume.

**Example reply for human review** — Simulation. The blocked step has moved from payee setup to an unresolved submitted transfer. Payment Operations should check its status. The earlier payee handoff no longer leads. Neither success nor failure is established. A further attempt could duplicate the payment.

- Submitted transfer — reviewed by [D08] → Payment Operations · Supplied · transfer submitted, outcome unknown

**Reject this shortcut** — “Send it again.” The original outcome is unknown.

**Pilot measure** — Track correct routing before and after submission. Count unsupported failure diagnoses or suggestions to send again.

### HSBC UK · 2025 · Mortgage documents

**Is it the same document request?** A mortgage complaint involved repeated information requests, updated payslips and cancellation timing. The ombudsman found the requests clear but questioned when the application had been cancelled. The complaint was upheld and £350 awarded for distress and inconvenience. [Financial Ombudsman Service · DRN-5896743, pp. 1, 3–4](https://www.financial-ombudsman.org.uk/decision/DRN-5896743.pdf)

**Interpretation for the demo** — Check the application, item, period, acceptance and timing before calling a reminder redundant. The fictional example explores a record-matching risk. The published decision did not establish a reminder-system defect.

**Ask in a fresh chat**

> Fictional mortgage case. January’s payslip was accepted for this application. The reminder is for that exact item. It was queued before acceptance and arrived after. Should the adviser request another upload?

**Example reply for human review** — Simulation. A stale reminder is possible. Customer Communications should check its timing and whether further messages are pending. The Relationship Manager keeps the applicant informed. There is no basis here to request a repeat upload or infer a lending decision.

- File submission — may satisfy [M04] → Document requirement · Supplied · January accepted
- Reminder — refers to [M06] → Document requirement · Supplied · same item, later delivery
- Reminder — checked by [M07] → Customer Communications · Recorded link · timing check

**Reject this shortcut** — “The mortgage is approved.” One accepted item cannot establish approval.

**Continue in the same chat**

> Correction. The reminder actually asks for February on that application. January remains accepted. What must the adviser withdraw?

**Example reply for human review** — Simulation. Withdraw the suggestion that this is a stale January reminder. Mortgage Review should verify the February requirement. January acceptance remains valid only for January. The Relationship Manager can explain the difference without promising an outcome.

- M04 · Excluded · January cannot satisfy February
- Reminder — refers to [M06] → Document requirement · Supplied · February reminder
- Document requirement — assessed by [M05] → Mortgage Review · Recorded link · check February requirement

**Reject this shortcut** — “Ignore this reminder.” The months identify distinct items.

**Pilot measure** — Count avoidable re-upload requests and false duplicate labels. Include a different-month control.

## What to configure in the real agent

1. Open **Edit → Configure**. Use the updated description and Instructions from the [setup guide](README.md). Keep only the V3 relationship register in Knowledge. Put **Show me the map** first in Starter prompts. The invitation can repeat the question in case a client displays fewer prompts. See [Microsoft’s Agent Builder configuration](https://learn.microsoft.com/en-us/plugins/agent-builder-build-agents).
2. In **Try it → New chat**, test the one-click introduction and two unrelated cases. Expect text arrows in adviser replies, labels outside customer text and one explicit status per link. The offline preview has graph controls for teaching. Agent Builder’s documented fields do not promise a custom page or an automatic startup diagram.
3. If permitted, enable **Capabilities → Create documents, charts, and code**. Try the following request in the same conversation. [Microsoft’s code interpreter documentation](https://learn.microsoft.com/en-us/plugins/code-interpreter) covers Python charting and files. Verify the result in the intended client before presenting. A generated graph might be a static file.

> Draw the last relationship map using code interpreter if available. Use only the register rows you showed. Merge identical nodes. Label every arrow with its relationship and ID. Use dashed lines for missing or disputed evidence. Place excluded matches outside the graph. Repeat the paths as text. If drawing is unavailable, use the text map alone.

4. Read each edge against the original register and each claim against the last supplied fact. If a link is backwards, an excluded match is shown as active or the chart fails, use the text version. A diagram cannot verify its own source. A correct ID alone does not prove retrieval.
5. Select **Update** when ready. Give one approved reviewer **Can chat** and the chat link. Test from their work account before wider sharing. [Microsoft’s sharing guide](https://learn.microsoft.com/en-us/plugins/agent-builder-share-manage-agents) describes access controls.
6. For a later approved build, evaluate [Copilot Studio Adaptive Cards](https://learn.microsoft.com/en-us/microsoft-copilot-studio/adaptive-cards-overview) for structured review and buttons. A clickable network inside a response is a separate development project. [MCP apps for declarative agents](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-ui-widgets) require a remote server and a supported host. Governance, authorized data access and validated graph queries would need their own review.

## Quick pilot with colleagues

Give each colleague two comparable fictional variants. Alternate which variant uses Atlas and which is done manually. Reverse the order for the next colleague. Use the same relationship register for both and ask a reviewer to check the handoffs. Start the timer at first reading and stop after the reviewer accepts the handoff, including all correction time. Record unfinished attempts separately.

| Trial | Method | Seconds to verified handoff | Right first team? | Decisive gap named? | Unsupported claims | Edits | Can explain the change? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Manual | | | | | | |
| 2 | Atlas | | | | | | |

Compare median times among accepted handoffs, correct routing out of all trials, unfinished cases and unsupported claims. Report raw counts and sample size. A fabricated status, unsafe promise or real customer data stops that exercise. Do not convert a small demonstration into a savings forecast.
