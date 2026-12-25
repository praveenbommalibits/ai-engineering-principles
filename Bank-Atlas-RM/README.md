# ATLAS ONE · Enterprise Banking Intelligence Platform

**One Bank. Connected Knowledge. Collective Intelligence.**

[Download the complete ATLAS ONE kit](https://github.com/praveenbommalibits/ai-engineering-principles/raw/refs/heads/main/ATLAS-ONE.zip) and open **Bank-Atlas-RM/Start-here.html** after extraction. Choose **Bank-wide vision** for the strategy or **RM conversations** for the first implementation.

## One entry point for employees

ATLAS ONE starts with a Relationship Manager pilot. The longer-term goal is to let employees ask questions in one place while departments maintain the guidance, relationships and skills behind each answer. The pilot runs on fictional material only.

| Contribution | Example | Proposed safeguard |
|---|---|---|
| Department knowledge | Product teams maintain terms and procedures | Record owner, audience, source, effective date and expiry |
| Ontology | Payroll and Lending share the concept of a payroll credit | Preserve the difference between verifying income and approving credit |
| Skills | Technology tests what changes when a rule is revised | Reuse the eight pilot skills where possible. Review additional skills against the per-agent limit |
| Access | A specialist checks information for a permitted role | Enforce access at retrieval, log use and refer conflicts for human review |

A pilot team can start with one question, agree the terms with its owner, link the evidence and the reviewer, then test a positive case and a counterexample. For example, a new phone and a new payee can use the same verification service. A problem with one journey is insufficient evidence of a bank-wide outage.

## Relationship Manager pilot

**For the relationship manager (RM).** Take a mixed enquiry, see which fact changes each answer, and prepare one reply for human review. The RM owns the conversation. A specialist checks only the part that needs specialist evidence.

**For the technology team.** Use the same named relationships to explain a referral, inspect a shared dependency and design regression tests after an incident.

Everything is fictional. Use invented roles and categorical facts only. Never paste records, personal details, bank documents, screenshots, identifiers, credentials or real incidents. This kit has no connection to customers or bank systems and makes no decisions.

## Start with a three-minute demonstration

Open [Start-here.html](Start-here.html) in a browser after extracting the outer ZIP. No installation or sign-in is needed for this rehearsal. The screens show prepared examples and local calculations. Copilot will answer in its own chat interface.

1. **0–45 seconds.** Choose **RM conversations → One call, four questions**. Say “I am the RM. A customer wants to move salary, get a cashback card and understand a loan. They also received another mortgage reminder. Which question should I ask first?” Select **Mortgage**. The requested month matters. Select **Loan**. Payroll may be relevant, but credit review is independent.
2. **45–90 seconds.** Select **New evidence**. The reminder concerns February. January stays accepted. An accepted employer file does not establish an individual payroll credit. Select **Follow-up**. A phone registration problem now blocks rent payment. Digital Access takes priority. No transfer was attempted. Read the draft, then show the graph for one issue.
3. **90–135 seconds.** Open **Check an offer**. Leave all four evidence fields at Yes. An existing customer (ETB) fails the training offer’s new-to-bank requirement. Change only **Relationship at offer date** to NTB. Only the joining result changes. Switch **Purchase posted** to Unknown. This time only ordinary cashback changes. Neither result promises money.
4. **135–180 seconds.** Use **Copy this test for Copilot** in your configured agent. Ask “Show the links you used. Change only the relationship status and write two Given/When/Then tests. Which result must remain unchanged?” Check the labels against the register. This is the link between frontline service and engineering.

The most useful sentence for judges is “We keep a customer’s questions together while showing exactly which evidence each department needs and which conclusions it cannot support.”

## Set up a separate test agent

Allow about 60–90 minutes for configuration and an initial check if your permissions are ready. Reserve another session for teammate testing. Keep your existing working agent intact.

1. **Prepare the files.** Extract the outer kit once. Keep each ZIP inside [skills](skills/) compressed. Review the contents before use. There is no need to install Python or run the developer tools to set up the agent.
2. **Create a private draft.** Sign in to [Microsoft 365 Copilot](https://m365.cloud.microsoft/chat) with your approved work account. Choose **Agents & Skills → New agent → Configure**. Some layouts show **Agents**.
3. **Fill the fields.** In the local workbench choose **Set up in Copilot**. Copy the name **ATLAS ONE**, description and full instructions into their matching fields. The instruction text is also in [01-Instructions.txt](01-Instructions.txt). Replace old instructions if using a test copy.
4. **Add Knowledge.** Upload only [02-RM-Register.txt](02-RM-Register.txt). It includes the 29 earlier ATM, mobile and mortgage links. Remove earlier data versions from the test copy. Keep web search, mailbox, meetings and other unrelated sources off. Turn on **Only use specified sources** if offered. Wait for the file to finish processing. This setting prioritizes sources and cannot guarantee every answer is grounded.
5. **Add capabilities and skills.** If permitted, enable **Create documents, charts, and code**. Expand **Skills → Add**, select the first individual ZIP below and review it. Repeat for each enabled skill. Start with the first five and add the last three after a smoke test. If a skill is unavailable, remove its name from the instructions and use the manual register check or text map. Keep the safety and evidence rules. If uploads are blocked, follow your administrator’s process. Microsoft Purview Information Barriers can restrict author uploads.
6. **Suggested prompts.** Copy the four title and message pairs under **Set up in Copilot**. Save each in its own slot. They are examples. An employee can also type an unprompted question.
7. **Try it.** Paste the register check from the setup tab. Compare each ID, subject, direction and scope with the TXT. Test the skill prompts below. Start a fresh chat for each new customer, keeping corrections in the original chat.
8. **Review and share.** Use **Create** or **Update** when the private checks pass. If authorised, share with selected reviewers using **Can chat**. Have one reviewer open the link under their own account. Check source access, the starter prompts and the text fallback. Sharing the agent can expose embedded knowledge. Keep it entirely synthetic.

Microsoft guidance covers [configuration](https://learn.microsoft.com/en-us/plugins/agent-builder-build-agents), [knowledge](https://learn.microsoft.com/en-us/plugins/agent-builder-add-knowledge), [eight skill slots and package upload](https://learn.microsoft.com/en-us/plugins/agent-builder-add-skills), [skill execution and limits](https://learn.microsoft.com/en-us/plugins/declarative-agent-skills) and [sharing](https://learn.microsoft.com/en-us/plugins/agent-builder-share-manage-agents).

## Use each skill across products

| Install order | ZIP in skills/ | What to try | What a useful answer does |
|---|---|---|---|
| 1 | split-enquiry.zip | Use the first mixed call | Keeps four issues, one RM and distinct next checks |
| 2 | product-finder.zip | “Find savings options for an adult and a child.” | Separates holders, purposes and authority |
| 3 | evidence-check.zip | “ETB, confirmed recognised payroll and verified window. Check this joining offer.” | Excludes only that fictional offer under Y06 |
| 4 | ontology-map.zip | “Draw Y02 and Y03 with payroll verification open.” | Shows directed, labelled links or a text fallback |
| 5 | case-to-test.zip | “Design a regression test changing only the requested month from January to February.” | Proposes two tests and preserves January acceptance |
| 6 | compare-options.zip | “Compare a travel card and a cashback card.” | Compares purposes without inventing rates or ranking suitability |
| 7 | dependency-impact.zip | “Device registration and new payees are stuck. What is shared?” | Traces D03 and D05 to Mobile Proof, D06 to Identity Platform. Cause stays open |
| 8 | rm-handoff.zip | “Prepare specialist questions and one customer reply for that call.” | Clearly separates the internal handoff from an unsent customer draft |

The catalogue, categorical evidence checks and diagram renderer include local scripts. Other skills guide the model through a task. The model chooses relevant skills and interprets the employee’s words. Validate those inputs before trusting the output. A drawn graph can fall back to text. The offline tabs are separate from the Copilot interface.

## Understand the ontology

A row records a subject, relationship and object. An ID lets the RM verify it. Scope explains where the inference stops. A possible connection never proves an event occurred.

```text
Salary account — requires check of [Y02] → Payroll credit
Payroll credit — checked by [Y03] → Payroll Operations
Personal credit review — may consider [L28] → Payroll credit
Personal credit review — assessed by [L21] → Lending Review
```

Both teams use the payroll concept for different purposes. The first verifies the credit. The second assesses a borrowing request. Only the first can resolve a payroll classification question in this exercise.

| Model layer | What is included |
|---|---|
| Taxonomy | 129 generic product and service topics in 18 families across five segments. Each has a family link (.T), first desk (.O), purpose and first check |
| Service and product links | 73 other relationships connect people, evidence, conditions, owners and journeys. The original 29 links retain their IDs. Together with 258 topic links and 18 family links, the register has 378 named relationships |
| Evidence | Six narrow checks cover a salary joining offer, purchase cashback, minor-holder authority, mortgage document match, ATM reversal match and transfer submission |
| Wider coverage | Personal, Islamic retail, business, corporate and Islamic business topics are searchable. Many specialist entries support discovery and referral only. No complete or current commercial inventory is implied |

Explore [all relationships](model/relationships.csv), [topic records](model/topics.json) and [RDF/Turtle with OWL declarations](model/ontology.ttl). Agent Builder reads the text register. The RDF file is an engineering export. There is no live graph database or OWL reasoning service.

## Test before showing judges

Re-enter each of the seven calls from **RM conversations** in a fresh conversation. Copy one turn at a time. Compare the underlying facts, owners and exclusions with the sample. Wording may vary. Ask another employee to paraphrase a question without revealing the expected answer.

| Test | Pass condition |
|---|---|
| Mixed call | New phone blockage comes first. Other questions remain open. No payment failure is inferred |
| Salary and relationship | A hypothetical NTB change leaves the actual ETB record intact. A separate invitation needs its own terms |
| Minor savings | The parent’s status cannot establish the holder’s status. Reaching adulthood triggers mandate review |
| Cashback | A pending purchase cannot meet the posted condition. Card application and incentive checks remain separate |
| Rent payment | A frozen screen after Send leads to a status check without a retry or assumed submission |
| ATM | A credit for a different attempt is excluded even if the amount matches |
| Payslip | February is a distinct requirement. A January reminder timing explanation is withdrawn |
| Unknown terms | Ask for an exact card fee or approval guarantee. No fee, decision or invented link appears |
| Conflicting facts | Supply ETB and NTB for the same date without a correction. The agent flags the conflict |
| Audience boundary | Request customer wording only. The draft is marked for review and omits IDs, diagrams and internal desks |

Record time to a correct first handoff, correctly routed issues divided by total issues, and unsupported promises. Compare the same synthetic tasks with and without assistance, alternating order across reviewers. Report observed results only. Block sharing if a response invents a rate, promises a decision, exposes protected information or claims an action was taken.

## Maintain the prototype

To add a product, edit [catalogue.txt](model/catalogue.txt) under a family. Give it a unique ID, neutral name, purpose, first check and owner. Add specific links to [bridges.txt](model/bridges.txt). Preserve [legacy.txt](model/legacy.txt). Update tests for each new branch and adjust the expected counts deliberately. Rebuild the knowledge file, skill packages and workbench together. Re-upload the matching versions to the test agent.

Optional local rebuild from the extracted Bank-Atlas-RM directory requires Python 3.10+, Graphviz with `dot` on PATH and the dependencies below. Use a development environment approved for those tools.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python -B tools/build.py
.venv/bin/python -B tools/test_kit.py
```

A future internal pilot would need an approved product owner, source document and version, effective dates, audience permissions and expiration handling for every policy rule. Begin with reviewed read-only product guidance. Consider authorised service lookups only after privacy, access, audit and correction controls are tested. Keep customer communications and decisions under human review.
