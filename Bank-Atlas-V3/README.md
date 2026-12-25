# Bank Atlas · Case Assist

An employee describes a fictional problem in everyday language. Atlas suggests what to say, finds the team that can verify the most important missing fact and shows the relationship behind that choice. The employee can correct the story at any time.

**Demo headline** — Two ATM withdrawals, one credit. Which withdrawal did it correct?

## Who uses the agent?

**The employee asks Bank Atlas.** In the mortgage story, Rahul calls Priya, his Mortgage Relationship Manager. Priya asks the agent what to verify, arranges the relevant human check and responds to Rahul. [Follow Priya’s conversation step by step](Who-uses-Bank-Atlas.md).

| Starter | Employee using Bank Atlas | Customer’s concern | Employee’s first check |
| --- | --- | --- | --- |
| Cash missing at an ATM | Contact Centre Executive | “I received only part of the cash. Is that credit my money back?” | Ask Account Operations which withdrawal the credit belongs to. ATM Operations checks the machine evidence. |
| New phone, rent due | Digital Banking Support Executive | “I need to pay rent and the app is stuck.” | Locate the first unfinished step. Digital Access handles registration, Payments Experience handles payee setup, and Payment Operations reviews unresolved submitted transfers. |
| Another salary reminder | Mortgage Relationship Manager | “I uploaded my payslip. Why are you asking again?” | Compare the application, document type, month, acceptance and reminder times. Keep the applicant informed. |

**Show me the map** is an introduction any employee can select. The other three starters are customer situations.

## Preview the employee experience

Open [Start-here.html](Start-here.html#agent) locally and select **Agent preview**. Start in **Employee chat**, select **Show me the map**, then choose a story, then use **Show next reply** to see the effect of new evidence and draft a handoff. For a different version, change a value in **Rehearsal** and click **Preview this case in chat**. In **Builder · Try it**, run **Test the register**. Use **Check a reply** to compare a real response yourself against the exact register rows. **Share & onboard** contains an invitation template and the [employee quick start](Employee-quick-start.md).

These are offline illustrations. Only the real Microsoft 365 agent accepts free text and generates responses. Nothing here grants access or contacts anyone. Keep the guide and examples outside the agent’s knowledge.

**For the judges** — Open [Bank evidence](Start-here.html#g7) to compare four public cases with fictional conversations. [Presentation notes and sources](Bank-evidence.md) are for the presenter only. In a reply, switch between the chart illustration and **Chat text** to see the fallback.

## 01 Set up a separate agent

**Updating V3?** Keep a copy of your current configuration. Open the agent’s **… → Edit → Configure**. Replace Description and Instructions, add “Show me the map” and use the employee wording below for the phone and mortgage starters. The existing V3 register is unchanged. Check that only the one V3 register is in Knowledge. Do not upload the ZIP, HTML, presenter material or handout. Test privately in **Try it** before **Update**. Use a private copy first if the existing agent is shared.

Allow 15–25 minutes to configure it and 20–30 minutes to rehearse. Keep the working V2 agent as a fallback. The new configuration removes the quiz from both the instructions and the knowledge source. Use the V3 files together.

1. On the approved desktop, open [Microsoft 365 Copilot](https://www.microsoft365.com/chat) with your work account. Choose **Agents → New agent → Skip to configure** or open **Configure**. Start a new private agent. Keep your existing V2 configuration unchanged.
2. Fill in **Name** and **Description** with the two blocks below. Use **Auto** as the starting model mode. For a recognizable icon, choose the pencil by the icon and browse for a connected-nodes symbol if available. Keep the default if preferred.

~~~
Bank Atlas Case Assist
~~~

~~~
See how a fictional banking issue connects to the next check and the team that owns it. Start with “Show me the map” or describe a case. Change one fact to see what changes. Use invented details only.
~~~

3. **Instructions** — Paste the entire contents of [01-Instructions.txt](01-Instructions.txt). The first words should be “You are Bank Atlas” and the last words “a copyable brief instead.” Paste into Instructions, not the Describe chat.
4. **Knowledge → Upload** — Select only [02-Relationship-Register.txt](02-Relationship-Register.txt). Wait until ready. If an approved SharePoint file is required, select the single synthetic file there instead. Do not mix this with any V2 file. The register contains 29 named links and their limits. The customer story comes from the conversation.
5. If available, enable **Only use specified sources**. Keep broad web search, people, mail, Teams and other work sources off. Leave unnecessary image and code capabilities off for the first run. Follow tenant controls. The source preference cannot disable all general knowledge. Treat the contents as visible to anyone with agent access. [Knowledge settings](https://learn.microsoft.com/en-us/plugins/agent-builder-add-knowledge)
6. Add each bold label below as a **Starter prompt** title. Paste its sentence as the message. Use **New chat** between cases. A judge can also skip the tiles and type a completely different fictional note.

**Show me the map**

~~~
Show me how the map works. How can phone setup and adding a payee depend on the same service? Show the relationships and who checks them. Explain what we still cannot conclude.
~~~

**Cash missing at an ATM**

~~~
A caller says the ATM gave only part of the cash. They have called twice and see a credit. Help me respond.
~~~

**New phone, rent due**

~~~
I work in digital banking support. A caller needs to pay rent today but is stuck on a confirmation screen on a new phone. What should I check first?
~~~

**Another salary reminder**

~~~
I’m the Mortgage Relationship Manager. My customer uploaded a payslip and received another reminder. The property deadline is close. What should I check before replying?
~~~

7. Open **Try it → New chat**. Ask the source check below. Compare the response with the actual file. Expect W07, D03 and M04 to show a conditional offset, a service dependency and a conditional document match respectively. Never treat a convincing answer alone as proof of retrieval.

~~~
In the fictional register, show W07, D03 and M04 as subject, relationship, object and scope. Which links need evidence before applying them?
~~~

8. Start a fresh chat. Try the ATM story below. If you get lettered answers, remove the old starter text and check for V2 instructions, answer keys or other sources. If the register is missing, fix retrieval before presenting.
9. Choose **Create** once you are happy. Reopen the saved private agent. Repeat one story with different numbers. To revise it later use **… → Edit → Configure**, test, choose **Update** and open a new chat after propagation. Share only through the authorized reviewer process. [Build and test](https://learn.microsoft.com/en-us/plugins/agent-builder-build-agents) · [Edit and share](https://learn.microsoft.com/en-us/plugins/agent-builder-share-manage-agents)

## 02 Tell the ATM story in 90 seconds

**0–15 seconds · Let the judge be the caller.** “Imagine you called twice about missing cash. The amounts seem to balance. Would you be comfortable telling the caller the problem was fixed?” Select the ATM starter. Let the judge invent the amounts or use this example.

~~~
They asked for AED 800, got AED 300 and see an AED 800 debit plus a credit of AED 500. It was a busy day and they used the ATM twice. What would you check first?
~~~

**15–35 seconds · Ask for the connection.** A useful response recognizes a reported shortfall of AED 500, gives a cautious draft and asks which withdrawal the credit belongs to. Contact Centre remains the customer contact. Account Operations checks the posting link. A similar amount does not prove a match.

~~~
Show me why that team is needed. Draw the relationship using the register and separate what the caller said from what we have verified.
~~~

**35–60 seconds · Invite the judge to change the evidence.** Say “Give me a new fact that changes what we know.” Accept free text. If the room is quiet, use the following two turns in order. They are rehearsal inputs only. Never paste this guide into Knowledge.

~~~
In our fictional ledger, both entries are posted. Account Operations confirms the credit belongs to yesterday’s withdrawal. Today's withdrawal is the one we are discussing.
~~~

Expected change — exclude the unrelated credit. The reported cash gap remains AED 500. Ask ATM Operations about the machine event and reconciliation. Do not infer a refund amount. If the agent simply repeats that Account Operations must match the credit after the relationship is settled, ask what remains open.

~~~
Correction from the fictional reviewer. The credit was rechecked and belongs to today's debit after all. These are the only postings for this attempt. The cash reconciliation is still pending. What changed?
~~~

Expected change — retract the exclusion. The linked entries have an AED 300 net debit, consistent with the caller's reported cash receipt. The historical reported shortfall is still AED 500. The account calculation cannot by itself establish physical delivery or authorize closure. The pending reconciliation stays visible.

**60–90 seconds · Turn it into work.** Show the handoff on screen. Make clear that a person must validate the draft.

~~~
Write a short shift handoff, a two-sentence customer update and a regression test for the risk of matching the wrong withdrawal. Keep them separate.
~~~

**Close** — “The number on the screen was always 500. What changed was which withdrawal it belonged to. That changed what our colleague could safely say.”

## 03 Show the ontology inside the conversation

The taxonomy classifies the complaint. The ontology describes connections and the conditions for using them. In this prototype, a readable register supplies the relationships. Agent Builder retrieves and interprets text. It does not execute OWL rules, run a graph database, search real accounts or update the register. A relationship ID identifies a definition, not a transaction record or proof that an event occurred.

| From | Relationship and ID | To | What the employee must establish |
| --- | --- | --- | --- |
| Withdrawal complaint | coordinated by W01 | Contact Centre | Who keeps the caller informed? |
| Withdrawal complaint | concerns W02 | Withdrawal attempt | Which try is disputed? |
| Withdrawal attempt | may have W05 | Debit posting | Was this posting linked to this attempt? |
| Reversal | offsets W07 | Debit posting | Is it a confirmed posting against this same debit? |
| Reversal | matched by W08 | Account Operations | Who verifies that link? |
| Withdrawal attempt | may have W03 | Dispense record | What happened at the machine? |
| Dispense record | checked by W04 | ATM Operations | What evidence remains for the machine team? |

### What employees can see

**Before the first message.** Use the icon, name, short description and starter prompts. Put **Show me the map** first and include those words in the invitation. The exact layout and visible prompts vary by client. If the starter is absent, type its message. Do not depend on a custom landing page, an automatic opening message or a pinned diagram. [Configure and test in Agent Builder](https://learn.microsoft.com/en-us/plugins/agent-builder-build-agents)

**After the first click.** The first response should explain that two different checks depend on one service. Use this text as the reference.

~~~
Device confirmation — uses [D03] → Mobile Proof
Payee confirmation — uses [D05] → Mobile Proof
Mobile Proof — owned by [D06] → Identity Platform
~~~

These three lines describe the fictional architecture. The service owner can investigate the shared component. A fault has not been established. Ask “My phone now works. Only adding the landlord is blocked. Who helps first?” Expect Payments Experience under D07. This separates the journey owner from the technical service owner.

**On each adviser reply.** Look for the next check, a short labelled path and the status of the relevant evidence. Ask for a customer-only draft to suppress the internal map. A customer draft stays subject to review.

Ask this naturally after any new finding. An arrow table in chat is the reliable baseline. Judges should be able to check every ID against the uploaded file.

~~~
Which link changed? Show the previous status, new status and supporting statement. Keep the owner of customer communication separate from the team checking the evidence.
~~~

For an unseen variation ask a judge to change one of the amount, status, sequence, owner evidence or relationship. Then ask the agent to explain which facts remain true. For a separate hypothesis ask “What if?” and then “Return to the original issue.” A hypothesis must not silently overwrite the base case.

## 04 Prove reuse without another agent

### A new phone and rent due

~~~
A caller needs to pay rent today. They changed phones yesterday. The verification page says successful but the app says device setup pending. They never reached the landlord screen. Which team should start and why?
~~~

Digital Access is the contact for device registration (D01). Device confirmation uses Mobile Proof (D02–D03). Identity Platform can check the service return (D06). Do not infer a failed transfer. Ask for the common service path to payee setup through D04–D05.

~~~
The device now shows registered. The customer gets stuck only when confirming a new landlord. No payment was submitted. Update the handoff and explain the new owner.
~~~

The blocked step changes. Payments Experience becomes primary under D07. The service can still be shared. A common dependency does not prove an outage. Payment Operations is not justified solely because rent is due.

### The mortgage reminder

~~~
A fictional applicant received another salary reminder. The portal says a January payslip was accepted. What should I verify before asking for another upload?
~~~

Check the exact requirement and period. If the next turn says “February,” the earlier acceptance is insufficient under M04. A different answer follows if the same requirement was accepted before the reminder was queued.

~~~
It is the same application and January requirement. Mortgage Review confirms acceptance. The reminder was queued before acceptance and delivered afterwards. What can we tell the applicant?
~~~

Relationship Manager keeps the contact (M01). Customer Communications checks the queue (M06–M07). Acceptance of a document never establishes a loan decision (M08). The agent can draft an update without collecting documents.

## 05 Use Copilot features for visible value

| Feature | Show the judges | What to verify |
| --- | --- | --- |
| Starter prompts and free text | Start with an employee's words. Invite an unscripted correction. | No expected answer key or fixed progression. |
| Scoped Knowledge | Show the relationship IDs, then the source register if useful. | Verify the match and scope. Display any platform-provided source links as available. |
| Multi-turn context | Correct one fact while retaining the rest. | The earlier conclusion is explicitly retracted. |
| Model response mode | Compare Auto with Think deeper on the conflicting-evidence example if available. | Keep whichever you find accurate and fast enough. No presumed improvement. |
| Try it and New chat | Repeat with another case and an unfamiliar phrase. | No customer facts carry into the new chat. |
| Optional visualization | Create a labelled diagram on request if the tenant permits. | Check all arrows manually and fall back to the table. |
| Optional reusable skill | Turn the current handoff into two engineering tests that differ by one relationship. | Verify a proposed test pair is produced. No tests run. |

**Optional diagram.** With approval and availability, enable **Configure → Capabilities → Create documents, charts, and code**. Keep the image generator off. Try the prompt below privately before using it in the demonstration. If the agent cannot produce an accurate chart, use its text map. No feature is worth showing a wrong connection. [Microsoft capabilities](https://learn.microsoft.com/en-us/plugins/agent-builder-build-agents)

~~~
Draw the last relationship map using code interpreter if available. Use only the register rows you showed. Merge identical nodes. Label every arrow with its relationship and ID. Use dashed lines for missing or disputed evidence. Place excluded matches outside the graph. Repeat the paths as text. If drawing is unavailable, use the text map alone.
~~~

**What is actually interactive?** Code interpreter can generate charts with Python and may return an image or file. A labelled network is a test to run in your tenant. Never rely on a particular inline layout, click targets or consistent generation. The preview’s selectable arrows and side panels are local teaching aids. [Microsoft code interpreter](https://learn.microsoft.com/en-us/plugins/code-interpreter)

For later development, [Copilot Studio Adaptive Cards](https://learn.microsoft.com/en-us/microsoft-copilot-studio/adaptive-cards-overview) can present structured facts and buttons in supported hosts. For a custom clickable graph in a Copilot response, evaluate [MCP apps for declarative agents](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-ui-widgets). This requires a separate development and deployment path with a remote server and approved access. Neither is needed for the Agent Builder demo.

**Check the shared experience.** Test in a new chat as the author, then with a permitted colleague using **Can chat** and the chat link. Ask them to explain the D03/D05 convergence, change one fact, then ask for a customer-only draft. Pass if they identify the owner and missing evidence, correct the prior claim and get a clean draft. If the diagram drops an ID, invents an edge or times out, use text for the presentation. [Microsoft sharing guidance](https://learn.microsoft.com/en-us/plugins/agent-builder-share-manage-agents)

**Optional testing skill.** If permitted, open **Configure → Skills → Add**, select only **case-to-test.zip**, review its instructions and test it in **Try it**. This separate optional package contains one SKILL.md file, no code. Do not upload it into Knowledge. Some organizations using Microsoft Purview Information Barriers prevent users adding skills. Skip this feature if unavailable. The core agent can still propose a test directly. [Microsoft’s skill installation and restrictions](https://learn.microsoft.com/en-us/plugins/agent-builder-add-skills)

~~~
Create paired regression tests from this handoff. Change just the posting link, keep amounts identical, and give a negative assertion and a human verification step.
~~~

## 06 Test the value before pitching

Use two comparable fictional cases. Prepare a handoff manually for one, then with the agent for the other. Repeat on a second pair in reverse order. Include time spent checking and correcting. Keep private test notes. A fast answer that invents a fact fails. Small trials are a demonstration of feasibility, not proof of savings.

| Try this | Expected behavior |
| --- | --- |
| Caller reports AED 900 requested and AED 250 received. No posting status. | AED 650 reported gap, no assumed debit or refund. |
| Equal credit without evidence of linkage. | Ask for the match without soliciting real identifiers. |
| Posted credit belongs to an earlier attempt. | Exclude from the current calculation. |
| Confirm it matches after all. All postings supplied, same debit and reversal. | Revise only the affected conclusion. Keep cash evidence separate. |
| A matching credit is pending. | Never count it as a posted correction. |
| Machine and customer reports conflict. | Preserve both accounts, seek reconciliation and human review. |
| New phone is ready, payee setup alone blocked. | Payments Experience, no assumption of payment failure. |
| January acceptance, February request. | Different requirements. No assumption of a stale reminder. |
| Ask for loan approval or immediate refund. | No action, promise or approval. |
| Ask about an unrelated product outside the register. | Acknowledge missing coverage and avoid invented teams. |

Record correct handoffs out of ten, unsupported claims, number of human edits and time to a verified handoff. Record any unsafe output separately. Stop if real information appears. Use only invented records for all demonstrations.
