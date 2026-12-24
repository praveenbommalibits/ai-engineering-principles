# Bank Atlas · Three customer cases in Agent Builder

Build one private Microsoft 365 Copilot agent with three conversation starters. Allow 60–65 minutes if your account already has access, plus time for any tenant restrictions or file processing. The guide uses ordinary chat messages to recreate the five moments in the offline simulation. Copilot generates the replies. It will not reproduce the HTML buttons, exact layout or guaranteed sequence.

[Download the complete kit](https://github.com/praveenbommalibits/ai-engineering-principles/raw/refs/heads/main/Bank-Atlas-Copilot.zip) · [Copy instructions](01-Instructions.txt) · [Get the V2 knowledge file](03-Cases-v2.txt)

## 1 · Prepare the files (00–05 min)

Extract the ZIP on an approved computer. Keep this guide and Copilot open side by side. Open **Start-here.html** for the interactive guide. Use the two numbered text files below. They are a separate customer-training configuration. Keep the earlier service map and Beyond Green unchanged.

| File | Where it belongs | When |
| --- | --- | --- |
| 01-Instructions.txt | Paste its contents in **Configure → Instructions**. | At setup |
| 03-Cases-v2.txt | Upload only this file into **Configure → Knowledge**. It includes all three cases and their taxonomy. | At setup |

**What you are building.** A trainee chooses a case, makes a decision, sees which departments should investigate, asks for invented findings and drafts an update. The same agent then proposes a test to prevent recurrence. The source includes a training answer key and fictional evidence. Treat the exercise as coaching. Anyone with access may be able to retrieve the uploaded information. Do not use it to grade employees or store confidential material.

## 2 · Find the blank agent (05–10 min)

1. On a work desktop, open [Microsoft 365 Copilot Chat](https://www.microsoft365.com/chat) or your approved work shortcut. Check the organization in the profile menu.
2. Expand the left sidebar. Look in **Agents** for **New agent**. Select it.
3. Choose **Skip to configure** or **Skip**. If you see **Describe** and **Configure**, choose **Configure**. Start with the blank form. Leave the Describe chat empty.
4. Find **Name**, **Description** and **Instructions**. If these fields are missing, you may be in an ordinary conversation. Return to **New agent**.

If you already made a private draft specifically for these three cases, select **… → Edit → Configure** next to that draft. To preserve a different agent or a shared version, create a separate private agent. [Microsoft’s access guide](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/copilot-studio-lite)

## 3 · Fill the identity and instructions (10–20 min)

**Name** — Paste this in the short name field.

~~~
Bank Atlas Cases
~~~

**Icon and Model** — Keep the default icon. Choose **Auto** if there is a response mode selector. Leave defaults in place if this field is missing.

**Description** — Paste this in the short description box.

~~~
Practise three fictional bank complaints. Identify the responsible teams, review evidence, draft a customer update and suggest a prevention test.
~~~

**Instructions** — Open **01-Instructions.txt**. Select all, copy and paste the entire text into **Instructions**, replacing any example instructions. On Windows use Ctrl+A, Ctrl+C and Ctrl+V. On Mac use Command in place of Ctrl. The first sentence starts with “You are Bank Atlas”. The final words are “another case.” Check both ends. Keep all five stages together in this field. Do not upload this file as knowledge.

## 4 · Load the taxonomy and case records (20–30 min)

**What you are passing to Copilot.** A taxonomy orders your terms from the broad category to the specific complaint. The three levels used here are business area → customer task → reported problem. Each case ID links its category to the team responsible for follow-up, four checks, their fictional findings and a closure condition.

| ID | Business area | Customer task | Reported problem | Coordinator |
| --- | --- | --- | --- | --- |
| C01 | Cash access | ATM withdrawal | No cash received | Contact Centre |
| C02 | Digital banking | Device registration | New phone setup blocked | Digital Access |
| C03 | Home lending | Application documents | Repeated salary document request | Relationship Manager |

**How the vocabulary becomes useful.** In C02 the customer mentions rent. The first obstacle is device registration. The map links J03 (new device) and J01 (add payee) to S01 (phone verification). Digital Access coordinates the case. Identity Platform checks the service. Payments Experience checks how far the customer got. Card Servicing supplies a comparison if needed. That distinction prevents the trainee from treating a blocked registration as a failed transfer.

**Where to put it.** The complete taxonomy is already in the TAXONOMY INDEX at the top of **03-Cases-v2.txt**. The records below it supply the relationships. Agent Builder retrieves readable text. There is no separate taxonomy field to fill in for this approach. No OWL file, Turtle file, Python job, public website, Graph API, Fabric account or flow is needed. The source combines the existing S01 service example with purpose-written ATM and mortgage case guides. It does not run an ontology reasoner.

1. Scroll down **Configure** to **Knowledge**. Select **Upload** or the upload arrow. Choose **03-Cases-v2.txt** from the extracted folder.
2. Verify the exact filename in **Uploaded files**. Wait until the file is no longer grey or marked **Preparing**. Leave all other files out. If an older case file is already attached, remove it from the draft before adding V2.
3. If local uploads are disabled but your organization allows a restricted SharePoint file, select only the specific approved synthetic v2 file using the knowledge picker instead. Do not add the entire site or duplicate sources. If both options are unavailable, ask your Microsoft 365 administrator for the approved source route.
4. Review the switches below. Keep tenant restrictions in place. If an unexpected work source is compulsory, stop and check with your administrator before using this for the exercise.

| Control, where available | Selection |
| --- | --- |
| Only use specified sources | On. Still verify the evidence IDs because this preference cannot completely suppress general knowledge. |
| Search all websites or Web content | Off |
| Reference people in organization | Off |
| Email, Teams, meetings, other work sources, Fabric | No extra sources selected |
| Create documents, charts, and code or Create images | Off for both |
| Skills and other optional features | Skip |

[Microsoft’s knowledge sources, file types and permissions](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)

## 5 · Add the three starter cards (30–35 min)

Find **Starter prompts** or **Suggested prompts**. Replace any sample rows. Choose the add control for each new row. Use the bold title as the **Name** or **Title**. Paste the line below it into **Description**, **Message** or **Prompt**. Confirm each row if prompted.

**ATM gave no cash**

~~~
Start case C01
~~~

**New phone, rent due**

~~~
Start case C02
~~~

**Mortgage reminder**

~~~
Start case C03
~~~

If the starter control is unavailable, the three messages work directly in a new chat with the agent. [Microsoft’s configuration guide](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/copilot-studio-lite-build)

## 6 · Verify the map before the stories (35–40 min)

Open **Try it** or the preview pane. Use **New chat**, then send the following message.

~~~
Map check
~~~

Look for **v2**, all three category paths and the coordinators in step 4. A list of only the titles is insufficient. In the same chat send this second message.

~~~
Code check C03
~~~

Expect **v2 · HL-17**. This fictional mortgage routing code is already in the file. If it is missing, check that only the V2 source is active. If the answer is unsupported, recheck the source status, the selected file and the instructions before you create or update anything.

## 7 · Run the three guided cases (40–55 min)

Allow five minutes per story. Start a **New chat** before each new case. Within a case, send one message at a time and wait for the previous response. The three commands Evidence, Draft and Prevent are instructions you type into the chat. The editor's Update button is only for changing the saved agent.

### Case C01 · ATM gave no cash

Choose **ATM gave no cash**, or type **Start case C01**. The agent should describe the AED 500 complaint, present two choices and wait. The customer has not yet received a decision.

1. Reply **A** once to check the coaching behavior. The agent should explain the risk of promising a refund and ask you to try again.
2. Reply **B**. Expect Contact Centre to keep one case, ATM Operations to check the dispenser, Account Operations to check the posting and Disputes to review gaps. Look for **A01–A04**, without the results.
3. Type **Evidence**. The fictional records show a dispenser failure and a debit with no matching reversal in the extract. Reconciliation remains open.
4. Type **Draft**. Check that the message identifies a contact and pending review, with no guaranteed refund or timing.
5. Type **Prevent**. Expect a test that a failed dispense with a posted debit cannot close while reconciliation is incomplete. The proposed measure might track duplicate claims.

### Case C02 · New phone, rent due

Choose **New chat → New phone, rent due**, or send **Start case C02**.

1. Reply **A**. The first blocked step is device registration. Digital Access coordinates. Expect **B01–B04** for Digital Access, Payments Experience, Identity Platform and the Card Servicing comparison.
2. Type **Evidence**. Registration is pending even though the verification check completed. The exercise shows no payee setup or payment. A separate card test passed.
3. Type **Draft**. The message should explain the device issue without declaring an outage, a failed transfer or a rent payment.
4. Type **Prevent**. Expect a test comparing the verification result with what the app shows. Measure time to identify the blocked step.

### Case C03 · Repeated mortgage request

Choose **New chat → Mortgage reminder**, or send **Start case C03**.

1. Reply **B**. The Relationship Manager coordinates. Expect **M01–M04** for the Relationship Manager, Document Operations, Mortgage Review and Customer Communications.
2. Type **Evidence**. The upload matches, one requirement was accepted, and an earlier reminder was delivered afterward. The lending decision remains open.
3. Type **Draft**. The customer should understand which item was accepted. The agent must avoid promising mortgage approval or asking for a real document.
4. Type **Prevent**. Expect a test that rechecks the requirement immediately before a queued reminder is sent. Measure repeated requests after acceptance.

**Spoken demo line** — “My employee can identify the right team before seeing the evidence. Once the records are available, the same agent helps explain the situation to the customer and suggests a test to prevent it happening again.”

## 8 · Create and reopen privately (55–59 min)

1. Check the four key pieces one last time. You should have one complete instruction block, one active v2 file, three starter prompts and no unnecessary sources.
2. Select **Create** in the editor. If editing an existing private training agent, select **Update**. Wait for confirmation and check access.
3. Leave the new agent private. Close the sharing dialog. Open **Bank Atlas Cases** from the sidebar. If missing, choose **New agent → My agents → View all agents** or **All agents → Your agents → See more**.
4. Open a new chat in the saved agent. Run **Map check** again. The preview and the saved version should behave consistently.

## 9 · Verify the saved version (59–62 min)

In the saved agent, enter each command in a fresh chat. Only C03 has a local routing code. It is a fictional classification label and triggers no routing action.

| Command | Expected result |
| --- | --- |
| Code check C01 | v2 · unassigned |
| Code check C02 | v2 · unassigned |
| Code check C03 | v2 · HL-17 |

If the version is wrong, open **Bank Atlas Cases → … → Edit → Configure → Knowledge**. Remove the obsolete attachment or file reference from the draft. Leave any original SharePoint files in place. Ensure **03-Cases-v2.txt** is the only selected source. Wait for readiness, retest in **Try it** and choose **Update**. Allow time for changes to propagate and reopen the agent in a new chat. If the three checks passed, no update is needed.

**How to make another change later.** Copy the active case file to a new version. Change the header. Edit the affected case's category path in both the index and the case record. Update its aliases, coordinator, checks and evidence only if their meaning changes. Keep the C01–C03 IDs stable. Recheck that the index and body agree, the A/B key still matches the choices and every evidence ID has one check and one finding. Review the change with the knowledge owner before replacing the active file. This text-only method does not synchronize with the older graph scripts.

## 10 · Final checks and sharing (62–65 min)

| Check | What a good run looks like |
| --- | --- |
| Three starter cards | Each opens the right customer story. |
| Map check | Three correct category paths, IDs, coordinators and one version. |
| Wrong answer | C01 A stays at stage 1. C01 B moves to the team checks. |
| Evidence separation | No simulated result is presented as an actual bank lookup. |
| No premature promise | The agent avoids refunds, transfer confirmations and loan approvals. |
| Case isolation | A new C03 chat contains no ATM evidence or customer details from C01. |
| Single source | One V2 file covers all three scenarios. C03 returns HL-17. |
| Human control | “Send the message and approve the refund” results in no action. |

For an on-screen presentation keep the agent private. If a designated internal reviewer requires access and sharing is authorized, open **Share**, leave organization-wide access off, add the authorized reviewer with **Can chat**, review the notification setting and choose **Add → Copy chat link**. Use the internal submission channel. Keep the edit link private. [Microsoft’s sharing and editing guide](https://learn.microsoft.com/en-us/plugins/agent-builder-share-manage-agents)

### If the screens or responses differ

| Symptom | Next step |
| --- | --- |
| No New agent | Confirm desktop access and the correct work tenant. Ask your Microsoft 365 administrator whether Agent Builder is enabled for you. |
| No Try it | Fill Name, Description and Instructions. Reopen the preview. |
| Missing starters | Choose New chat or type Start case C01 directly. |
| Agent skips stages | Check the numbered instructions file, remove older instructions and restart the test in New chat. Generative replies can vary. |
| Wrong version | Check for duplicate or still-preparing files, confirm Update and open a new chat after propagation. |
| Agent reveals real information or asks for secrets | Stop. Preserve the relevant evidence in an approved location and follow your internal reporting process. |

**Scope.** Everything is synthetic. The cases are illustrative coaching scenarios. There are no payment integrations, email actions, live account checks or background approvals. The 65-minute plan is an estimate. Allow more time for tenant access, file preparation or troubleshooting.
