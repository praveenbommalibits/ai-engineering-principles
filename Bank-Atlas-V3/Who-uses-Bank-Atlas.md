# Who asks Bank Atlas the question?

**Priya, the Mortgage Relationship Manager, types the question into Copilot.** Rahul, the customer, calls Priya. He never opens Bank Atlas. Priya uses it privately to decide what to verify, then reviews the suggested wording and speaks to Rahul herself.

If you are presenting the demo, **play Priya**. Read Rahul’s concern aloud. Type only the employee’s questions into the agent. All names, records and teams in this exercise are fictional.

## Which role do I play?

| Starter | Employee using Bank Atlas | Customer’s concern | Employee’s first check |
| --- | --- | --- | --- |
| Cash missing at an ATM | Contact Centre Executive | “I received only part of the cash. Is that credit my money back?” | Ask Account Operations which withdrawal the credit belongs to. ATM Operations checks the machine evidence. |
| New phone, rent due | Digital Banking Support Executive | “I need to pay rent and the app is stuck.” | Locate the first unfinished step. Digital Access handles registration, Payments Experience handles payee setup, and Payment Operations reviews unresolved submitted transfers. |
| Another salary reminder | Mortgage Relationship Manager | “I uploaded my payslip. Why are you asking again?” | Compare the application, document type, month, acceptance and reminder times. Keep the applicant informed. |

**Show me the map** is an introduction any employee can select. The other three starters are customer situations.

## Rehearse “Another salary reminder”

A salary reminder here means a request for proof of income for a home loan. The applicant is worried about a property deadline.

### 1. Rahul calls Priya

**Rahul, speaking on the phone**

> I uploaded my January payslip. I’ve just received another reminder, and my property booking expires tomorrow. Do I have to upload it again?

**Priya, speaking to Rahul**

> I understand why that’s worrying. Let me check which payslip the reminder refers to before asking you to send anything again.

At this point Rahul has reported an upload. Priya still needs to verify acceptance. An upload receipt alone only records submission (M02).

### 2. Priya opens Bank Atlas

For this exercise, assume Priya has verified that January’s payslip was accepted. She opens **Microsoft 365 Copilot → Bank Atlas Case Assist → New chat**. She can select **Another salary reminder** for the earlier stage of the story, or paste this more detailed question directly.

**Priya types into Copilot**

> I’m the Mortgage Relationship Manager. In this fictional case, January’s payslip was accepted. My customer has received another reminder and the property deadline is tomorrow. What should I verify before I respond?

**Example Bank Atlas reply · Simulation**

> Check whether the reminder refers to the same application, document type and month as the accepted payslip. Mortgage Review can confirm the exact requirement. You remain the customer’s contact. Which month does the reminder request?

The agent knows about January’s acceptance because Priya supplied that fact. It has no access to the customer’s application.

### 3. Priya supplies the reminder timing

**Priya types in the same chat**

> It’s the same application and the same January payslip. The reminder was queued before acceptance and delivered afterwards. What should I do next?

**Example Bank Atlas reply · Simulation**

> The reminder may have been waiting to go out when the payslip was accepted. Customer Communications can check the timing and whether any other reminders are pending. The reminder alone gives no reason to request another upload.

**Priya’s draft for human review**

> Your January payslip was accepted. The reminder may have been prepared before that happened. I’ll check whether anything else is outstanding.

Priya reviews the draft and decides what to say. If an internal check is needed, she arranges it through the approved process. Bank Atlas sends no messages and creates no tickets.

### 4. Let a judge change one fact

Before giving Rahul the draft, ask a judge to change the requested month. Keep the same conversation.

**Priya types**

> Correction. The reminder requests February’s payslip on the same application. January is still accepted. What changes, and what can I tell the applicant?

**Expected change** — Withdraw the earlier suggestion that the January reminder was delayed. Mortgage Review should verify the February requirement. January’s acceptance stands. Priya remains the customer contact.

**Revised draft for human review**

> Your January payslip was accepted. This reminder refers to February. I’ll check whether that separate item is still needed.

Neither version establishes a loan decision or guarantees the property deadline.

## How the relationships explain the handoff

| Question | Register link | Who acts in the fictional bank? |
| --- | --- | --- |
| Who updates Rahul? | Mortgage document query → coordinated by [M01] → Relationship Manager | Priya stays responsible for the conversation in both versions. |
| Which application and month does the file match? | File submission → matched by [M03] → Document Operations | Ahmed checks the file match if it is uncertain. |
| Does the accepted item cover the request? | File submission → may satisfy [M04] → Document requirement | January can cover the matching January requirement. It cannot cover February. |
| Which item is still outstanding? | Document requirement → assessed by [M05] → Mortgage Review | Sarah checks the precise requirement when the month changes or is unclear. |
| Which requirement triggered the reminder? | Reminder → refers to [M06] → Document requirement | Priya compares the reminder with the accepted item. |
| Was the reminder already queued? | Reminder → checked by [M07] → Customer Communications | John investigates timing when the reminder concerns the same accepted item. |

The employee asks for the relevant check. The fictional specialists do not all need to join the conversation. [Read the relationship register](02-Relationship-Register.txt).

## Show this in the offline simulation

1. Download and extract the V3 ZIP, then open **Start-here.html → Agent preview → Employee chat**.
2. Choose **Another salary reminder**. The message labelled **You · Priya, Mortgage Relationship Manager** is the employee’s question.
3. With the default settings, select **Show next reply** twice to add January acceptance and then the reminder timing. Inspect **M06** and **M07**.
4. For the month correction, open **Rehearsal → Repeated request**, choose **Same month and requirement**, then **Preview this case in chat → Show next reply**. Look for the excluded January match and the new February check under **M05**.

**Closing line for judges** — “Rahul speaks to one person throughout. Priya changes which team she consults because one fact changed. Bank Atlas shows her why.”
