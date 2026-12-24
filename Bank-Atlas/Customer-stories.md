# Bank Atlas · Three customer conversations

**Start with the ATM case.** Take the role of a contact centre adviser. At each decision, ask the audience what they would do before revealing the evidence. These roles, customer words and records are invented. No customer, account or live bank is involved.

[Download the offline interactive demo](https://github.com/praveenbommalibits/ai-engineering-principles/raw/refs/heads/main/Bank-Atlas/Demo.zip) · [Agent Builder setup](README.md#03-build-in-agent-builder) · [Public examples](#public-examples)

## A 90-second presentation

| Time | What to click | What to say |
| --- | --- | --- |
| 0–15 s | ATM gave no cash | “I can see the debit. Can I tell the caller they will get a refund?” |
| 15–30 s | Choose the single investigation, then Ask Atlas who can help | “The contact centre keeps the customer informed. Three other teams have a piece of the answer.” |
| 30–50 s | Reveal the team findings | “The machine recorded a failure. The account still shows the debit. What do we still need?” |
| 50–70 s | Draft a customer update | “Reconciliation is open. We can name the next step without making a financial commitment.” |
| 70–90 s | Prevent a repeat | “Measure repeat calls and duplicate cases. Test whether a failed dispense can leave a claim incorrectly marked complete.” |

These are scripted examples for the offline page. For a Copilot demonstration, use each pair of prompts below in sequence. The wording of a live agent's answer can vary.

## C01 · ATM gave no cash

> “The ATM gave me no cash, but my app shows AED 500 gone. I’ve already explained this twice. Who is looking into it?”

The customer needs one person to track the case. The screen alone cannot tell us what happened inside the ATM.

**First decision.** The app shows a debit. What can the adviser tell the customer? Track one investigation with a named contact. A debit and a cash dispense are different events. A person must compare the records and check for an existing adjustment before deciding the outcome.

**Contact Centre coordinates the follow-up.** One withdrawal attempt links the ATM event, account entry and dispute review. Each system answers a different question.

| Team | What to check | What the exercise reveals |
| --- | --- | --- |
| A01 · Contact Centre | Keep one case and agree who will give the next update. | The fictional case already exists. The adviser links the repeat call to it. |
| A02 · ATM Operations | Check what the machine recorded for that attempt. | The dispenser recorded a failure. Cash reconciliation is still outstanding. |
| A03 · Account Operations | Check the matching posting and any reversal or adjustment. | The debit was posted. No matching reversal appears in the supplied extract. |
| A04 · Disputes | Compare the records and identify the remaining evidence. | The reviewer needs the cash reconciliation before a financial decision. |

**The open issue.** Keep the case open. Cash reconciliation and a human decision are outstanding. No refund or posting has been made by Atlas.

**What the employee could say after checking the records**

> “We’ve linked your call to the existing case. Our ATM and account teams are checking the same withdrawal. I’ll remain your contact while the cash records are reviewed.”

**Before closing.** Close the simulation only after a reviewer records the outcome, checks the account record and confirms that the customer has been informed.

**Prevent a repeat.** Add a test for a posted debit with a failed dispense. Check that the case stays open while reconciliation is incomplete.

**Measure.** Repeat explanations and duplicate cases per withdrawal claim.

**Ask the agent first**

~~~
C01. An ATM gave no cash but the app shows an AED 500 debit. Who owns the follow-up and what evidence is missing?
~~~

**Then provide the fictional findings**

~~~
C01 exercise. A02 shows dispenser failure. A03 shows a debit and no reversal in the extract. Cash reconciliation is pending. Draft an update without promising a refund.
~~~

## C02 · New phone, rent due

> “I changed my phone. The app won’t finish registration, and I need to add my landlord before I can pay rent today.”

A customer describes a rent payment problem, but the first blocked step is registering a device. Sending them straight to transfers may send them in circles.

**First decision.** Where should the team begin? Check the first blocked step and related journeys. The customer describes a step before payment. Two tasks can rely on the same verification service without proving that service caused the problem.

**Digital Access coordinates the follow-up.** Register device J03 → P03 → Mobile Proof S01. Add payee J01 → P01 → S01. Card activation J02 → P02 → S01 is a comparison path, not a reported failure.

| Team | What to check | What the exercise reveals |
| --- | --- | --- |
| B01 · Digital Access | Identify the first incomplete step and coordinate the case. | The fictional registration attempt stopped at device confirmation P03. |
| B02 · Payments Experience | Determine whether the customer reached payee setup or submitted a payment. | In this exercise payee setup was never reached. No transfer appears in the exercise record. |
| B03 · Identity Platform | Compare the S01 verification result with the device confirmation record. | S01 recorded a completed check. Device registration still showed pending. |
| B04 · Card Servicing | If useful, compare another S01 path without opening a customer card complaint. | The separate card activation test completed. A bank-wide outage has not been established. |

**The open issue.** Digital Access and Identity Platform should compare the return from verification with the device status. A shared service is a lead, not a confirmed cause.

**What the employee could say after checking the records**

> “We’ve narrowed this to the step where your new phone is registered. Our digital team will follow it through and check that you can reach the add-payee screen.”

**Before closing.** Verify that the device shows registered and that the customer can reach payee setup under the normal controls. Do not infer that rent was paid.

**Prevent a repeat.** Give Beyond Green a fictional test where verification succeeds but the app remains pending. Check both the service result and the customer-visible status.

**Measure.** Time to identify the first blocked step and transfers between support queues.

**Ask the agent first**

~~~
C02. A customer changed phones and cannot register a device or add a landlord. Trace both paths. Which team starts, and what is still unknown?
~~~

**Then provide the fictional findings**

~~~
C02 exercise. B01 registration pending, B02 payee setup never reached, B03 verification complete, B04 card test passed. What should the team check next?
~~~

## C03 · Mortgage documents requested twice

> “I uploaded my salary document yesterday. Today I received the same request again. My property deadline is approaching. Do I have to start over?”

The customer has proof of upload. The reviewer still sees an open task. Asking for another copy may add delay and unnecessary handling of sensitive information.

**First decision.** What should the relationship manager do first? Check receipt, application matching and the open requirement. Uploading, matching and accepting a document are separate milestones. A reminder can be stale, or the reviewer may genuinely require something different.

**Relationship Manager coordinates the follow-up.** An upload receipt, a document matched to the correct application, the reviewer’s requirement and the reminder queue represent four different states.

| Team | What to check | What the exercise reveals |
| --- | --- | --- |
| M01 · Relationship Manager | Keep one point of contact and record the approaching deadline. | The fictional applicant has a receipt for the requested period. No document is needed in this demo. |
| M02 · Document Operations | Check whether the upload was linked to the intended application and period. | The fictional document index shows a match to the correct application and period. |
| M03 · Mortgage Review | Confirm whether this specific requirement is satisfied or a different item is needed. | The reviewer marked that one requirement satisfied. The lending decision is still open. |
| M04 · Customer Communications | Compare the time the reminder was queued with the latest review status. | The reminder was queued before M03 and delivered afterward. The team must check for further queued reminders. |

**The open issue.** The relationship manager can explain the checked item. Communications must verify that outdated reminders stop. The mortgage decision remains separate.

**What the employee could say after checking the records**

> “We’ve confirmed the salary document for this request is on file and the reviewer has accepted that item. We’re checking why you received another reminder. Your application is still under review.”

**Before closing.** Check that the item remains satisfied, no obsolete reminder is pending and the applicant knows whether anything else is required. Do not promise approval or a date.

**Prevent a repeat.** Test a reminder queued before acceptance. Recheck the current task state immediately before the simulated send.

**Measure.** Repeat document requests after acceptance and time to clarify the outstanding requirement.

**Ask the agent first**

~~~
C03. A mortgage applicant got a repeat salary document request after upload. Who should check what before we ask again?
~~~

**Then provide the fictional findings**

~~~
C03 exercise. M02 matched the upload, M03 confirms this requirement is satisfied, M04 shows an older reminder. Draft an update without predicting a lending outcome.
~~~


## Public examples

- **ATM cash shortfall.** [Emirates NBD describes missing or partially dispensed ATM cash](https://www.emiratesnbd.com/en/help-and-support/cash-not-dispensed-at-atm). The fictional AED 500 case illustrates why the customer report, machine status and account status need separate checks.
- **Device registration and cards.** Emirates NBD publishes support for [Smart Pass activation on a new device](https://www.emiratesnbd.com/en/help-and-support/activate-smart-pass) and [card activation](https://www.emiratesnbd.com/en/help-and-support/activate-your-credit-or-debit-card). Mobile Proof and the internal paths here are fictional. This example makes no claim about any bank’s actual architecture.
- **Repeated mortgage information requests.** [UK Financial Ombudsman decision DRN-5841482](https://www.financial-ombudsman.org.uk/decision/DRN-5841482.pdf) describes repeated information requests after a mortgage application had to restart. The decision identified the timing of the cancellation as the problem. Our stale reminder scenario is a separate fictional illustration.

## Is the agent effective?

Give a pair of employees matched synthetic cases. Have one begin with the plain case guide and the other with the agent, then reverse the order on a different case. Include time to verify the findings. Compare the percentage choosing the intended coordinator, missing evidence checks, unsupported customer commitments and minutes to a reviewed update. A fast answer with an unsupported financial promise fails. Track repeat contacts only in a properly approved pilot with suitable data. The exercise itself provides no evidence of bank-wide savings.
