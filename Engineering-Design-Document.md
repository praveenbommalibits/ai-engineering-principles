# Engineering Design Document (EDD) — Master Use Case Template

**Template version:** 4.2 draft | **Status:** Proposed for internal engineering and Quality review | **Source:** Project ATLAS EDD + enterprise AI engineering practices

> **Copy this template once per use case.** Assign an EDD ID and engineering owner, replace the `[Fill or link]` fields, and update the same controlled record as development progresses through AIT, verification, beta/UAT, deployment and production. The eight sections are the master structure. Use narrative explanations and architecture diagrams for design, repeatable registers for components and evidence, and checklists for completion gates. Replace prompts with your actual content; link equivalent controlled artifacts where they exist.

**How to complete it**

1. The Engineering Lead coordinates completion by the assigned roles in the ownership table. The Product Owner coordinates business and acceptance inputs, and the Solution Architect performs the final EDD review.
2. Complete the narrative design prompts with enough detail for a new engineer or reviewer to understand the implementation. Insert HLD/LLD and workflow diagrams. Use tables only for metadata, inventories, comparison and traceability, and checklists for outcome-based verification. Describe use-case-specific differences and decisions. Link existing platform controls, architecture, OpenAPI, data models, repository, test cases, pipeline results, risk records and runbooks to avoid reproducing them.
3. Mark fields Applied, Inherited (link the approved control and explain coverage), N/A (give rationale), or Pending (assign owner/date). Determine required assurance and independence through the organization's risk and regulatory process.
4. Complete the design progressively. Baseline the implementation before formal AIT entry, attach subsequent test and evaluation evidence, and update the approved EDD as built at production release. Keep sensitive data, credentials and regulated records in their approved systems of record.
5. Confirm the internal definition of AIT, formal stage gates, EDD numbering and approval authorities. The guidance below uses AIT as the organization's test-entry stage.

### Engineering roles and authorized actions

Assign the actual people before starting the use case. The Engineering Lead maintains the master EDD, the relevant team members complete their assigned content, and the Solution Architect performs the final review of each submitted EDD baseline. Product Owner and Engineering Lead coordinate business and technical release decisions, respectively. Follow any applicable organizational requirements for formal specialist or regulated approvals.

| Authorized role | EDD sections and areas owned | Actions and responsibilities | Review / decision authority | Assigned person |
| --- | --- | --- | --- | --- |
| **Product Owner** | 1, 3, 4, 6, 7, 8 — business scope, SME, QA/Quality/Validation coordination, UAT/beta and production acceptance | Define customer journey, intended use, acceptance criteria and business priorities. Coordinate domain SME, QA/test coverage, Quality/Validation reviews where required, business acceptance and customer/site readiness. Review shared-service business use and operational outcomes with the Engineering Lead. | Accept business requirements, UAT/beta outcomes and business readiness. Jointly confirm production go/no-go with the Engineering Lead through the approved workflow. | [Assign] |
| **Engineering Lead** | All sections — master EDD, technical delivery, NFRs, FinOps, shared services, operational readiness and release | Coordinate engineering contributors and EDD completion; own application engineering delivery, technical acceptance, tech stack, performance/reliability, token economics and cost forecast. Coordinate shared-agent ownership, compatibility and service readiness with Product Owner; oversee deployment, handover, incidents and engineering changes. | Confirm technical readiness, risk remediation and complete evidence; submit each baseline for Solution Architect final review. Jointly confirm production go/no-go with Product Owner. | [Assign] |
| **Solution Architect** | 1–8 — final EDD review | Review HLD, LLD, end-to-end design, architectural decisions, technology choices, AKS/Foundry topology, shared agents, integrations, security, NFRs, test/design traceability, deployment and operational readiness. Review the complete submitted baseline and record required rework. | **Final EDD design review** for each submitted baseline, with approval or rework and review evidence. | [Assign] |
| **Application / Development Engineers** | 2, 3, 4, 5, 6, 7 — detailed design and development | Prepare application LLD, component and sequence diagrams, business rules, APIs/events and integration design. Implement code, configuration and controls; execute unit/integration/regression testing, remediate issues, document implementation and provide technical evidence and deployment support. | Complete and verify assigned engineering deliverables; submit technical evidence to Engineering Lead. | [Assign] |
| **AI Engineering Lead** | 2, 3, 4, 5, 6, 7 — AI, data, platform and security engineering | Own model and agent design, inventory/counts, prompts, orchestration, tools, RAG, human oversight, token economics inputs and AI evaluation. Coordinate AKS/Foundry platform and namespace design, identity/networking, data design and AI/security threat controls, with approved platform/security owners where applicable. Carry data-engineering responsibilities when a dedicated Data Engineer is unavailable. | Confirm AI, data, platform and security engineering design/evidence within assigned authority; escalate specialist approvals and submit to Engineering Lead. | [Assign / Engineering Lead if same role] |
| **Data Engineer (if allocated)** | 2, 3, 4, 6, 7 — data design and lifecycle | Design source integrations, data models and data flow/lineage, ingestion, transformation, RAG/indexing, data quality, access, lifecycle and migration. Provide data and independent evaluation dataset evidence as applicable. The AI Engineering Lead covers these responsibilities when no dedicated Data Engineer is assigned. | Verify assigned data design, quality and migration evidence; submit to AI Engineering Lead. | [Assign / AI Engineering Lead] |
| **AI Ops / DevOps Engineer** | 2, 5, 6, 7, 8 — environments, CI/CD, release and support | Design and maintain pipeline, artifacts and version manifests, DEV/AIT/PT/UAT/production environments, AKS/Foundry deployment, infrastructure/configuration, monitoring/tracing, alerts, cost telemetry, rollback, DR and operational runbooks. Coordinate deployment execution, shared-service dependencies and support handover with Engineering Lead and Product Owner. | Confirm deployment and operational evidence; execute authorized deployments and rollback under approved change/release procedures. | [Assign] |

The Product Owner coordinates QA, Quality/Validation and domain/business SME responsibilities. The Engineering Lead owns overall EDD completeness, technical delivery, FinOps, shared-service coordination and operational readiness, with AI Engineering Lead and AI Ops/DevOps Engineer contributions. Formal security, validation or regulatory approvals are obtained through the existing applicable organizational processes.

**Master document coverage:** The completed EDD explains the intended use, customer journey, HLD/LLD, technology stack, agents/models and shared dependencies, data/security, token economics, observability, DEV/AIT/PT/UAT/production stages, engineering evidence and operational support.

**Template owner note:** At the end of section 8, the source crosswalk maps all 35 readable ATLAS headings to the eight sections. The supplied poster claims 39 sections, with four headings unavailable or unclear in the image. The official source EDD must be checked to confirm complete organizational coverage. External references support the template's design, subject to applicable organizational policies and regulatory requirements.

## 1. Use Case Overview and Requirements

**Purpose:** Establish the customer or business problem, the application context, the intended use and what the engineering team must demonstrate before release.

**How to complete:** Product/process owner and engineering lead complete the narrative and metadata, then link the requirements and risk records. Use a few meaningful paragraphs or bullets supported by diagrams or approved records. State the actual design and decisions.

### 1.1 Document and use-case identity

| Field | Response |
| --- | --- |
| EDD ID, version/status, last updated, target release/date | [Fill or link] |
| Use case ID/name, project or delivery stream, department, business process | [Fill or link] |
| Product Owner, Engineering Lead, Solution Architect, Development Engineers, AI Engineering Lead, Data Engineer if allocated, AI Ops / DevOps Engineer | [Fill or link] |
| Customer/user segments, channels, sites/regions, operating languages where relevant | [Fill or link] |
| Source repository, work items, pipeline, AI system or service inventory | [Fill or link] |
| Data classification, risk classification, applicability assessment reference | [Fill or link] |

### 1.2 Business context, customer journey and intended use

**Describe the problem and the customer or employee workflow.** Explain how the process works today, where the pain points occur, who uses the new solution, how the user initiates a request and the outcome they need.

[Write the business context, current and future workflow, participating roles, business benefit and measurable success criteria.]

**Customer journey:** Include the normal path from the entry channel (for example a web application, internal marketplace, Microsoft Teams, bot, API or event) to the user/business outcome. Describe exceptions, user feedback, access entitlements, review and escalation. Include a process diagram or journey map where useful.

[Insert customer journey / business process diagram and explain the critical steps.]

**Intended use and boundaries:** Define approved tasks, typical/rare inputs, expected outputs, business decision or action, AI autonomy, prohibited usage, foreseeable misuse, limitations, affected systems, sites and dependencies. Describe what happens when the solution cannot complete the task.

[Describe the intended use, scope, exclusions, assumptions and consequences of failure.]

**Applicability and risk:** Explain the applicable business/process criticality, regulated activity, data integrity, privacy, safety and security impacts. Record the role of the AI system and human decision authority. Reference formal approvals and applicable AI-use restrictions, as determined by authorized governance owners.

[Describe the classification and risk rationale, affected stakeholders and approved assessment references.]

### 1.3 Use-case relationships and deployment context

| Delivery stream / department | Use case / consuming workflow | AKS namespace or other runtime (by environment) | Shared services / other use cases | Owner |
| --- | --- | --- | --- | --- |
| [Project / department] | [Use case ID] | [Cluster / namespace / environment] | [Dependency] | [Responsible team] |

Explain whether the use case is standalone, a departmental solution, or a component in a cross-department journey. Identify dependencies and who provides/consumes shared functionality. Include assumption ID, impact if incorrect, dependency criticality and owner where applicable. Section 2 details deployment and shared interfaces.

[Explain departmental and shared-use-case relationships and assumptions.]

### 1.4 Requirements and traceability

Link the baselined functional, non-functional, data, security, AI-quality, human oversight, integration, safety and operational requirements. Critical controls must have a measurable verification method. Add rows or reference the controlled requirements matrix.

| Requirement / risk ID | Requirement and acceptance criterion | Design/control reference | Test/review method and evidence | Status |
| --- | --- | --- | --- | --- |
| [REQ-### / RISK-###] | [Specific measurable outcome] | [Design / work item] | [Test case/report] | [Planned / Verified / N/A] |

**Section completion checklist**

- [ ] Business context, customer journey, approved intended use, scope and success measures are clearly documented.
- [ ] Department, consuming use cases, owners, deployment sites, dependencies and risk/regulated-use assessment are identified.
- [ ] Functional, AI and non-functional requirements and acceptance criteria are traceable.

## 2. Solution Architecture and Design

**Purpose:** Provide an actual High-Level Design (HLD) and Low-Level Design (LLD) of the solution, showing how user channels, APIs, use-case-specific agents, shared agents, AKS workloads, Microsoft Foundry and enterprise systems operate together.

**How to complete:** Embed the HLD and LLD diagrams in the EDD, with their revision or an access-controlled versioned design reference. Write the associated design explanation below each visual. Maintain component/API/tool catalogues as expandable tables or linked approved registers. Reuse corporate reference diagrams and explicitly annotate the use-case-specific additions, selected boundaries and decisions.

### 2.1 High-Level Design (HLD)

#### High-level architecture diagram

Include the overall customer-to-service architecture. Show actors and customer channels; application/marketplace experience; API management or gateway and integration boundary; orchestration layer; departmental AKS cluster/namespace boundaries; locally owned and shared agents; Microsoft Foundry resources/projects, inference and tool connections; storage, retrieval, enterprise data and downstream systems; identity, network and trust boundaries; observability. Use explicit arrows, interfaces, environments and scope.

[Insert HLD diagram here. Attach the architecture view and versioned source link.]

#### Architecture narrative

Explain the technical outcome, major components and why this pattern was selected. Trace the customer request through gateway, orchestration, agent(s), model, data/tool service, human or deterministic control, response and business-system integration. Describe service ownership and the split between centrally managed platform and use-case components. State key trade-offs and alternatives, major technology/runtime choices, data classification and critical dependencies.

[Write the HLD explanation, architecture decisions, dependency boundaries and technology rationale.]

#### System context and component inventory

| Component / system ID | Purpose and role | Department / owner | Runtime / namespace or Foundry project | Interface / dependency | Criticality and failure impact |
| --- | --- | --- | --- | --- | --- |
| [Component] | [Responsibility] | [Owner] | [Runtime / location] | [Protocol / caller] | [Criticality] |

#### Technology stack and dependency inventory

Capture the actual technologies and supported versions selected for this use case and for its shared dependencies. Include the frontend/channel, gateway, orchestration, application runtime/language and frameworks, container base image, AKS/Kubernetes version or platform baseline, Foundry resource and model deployment, agent framework/SDK, API/event service, retrieval/embedding/search, storage/database, cache, integration, identity/secrets, CI/CD, testing and observability tooling. Include lifecycle/upgrade status, dependency/license and ownership decisions as applicable.

| Stack layer / component | Product, framework or service | Exact version / platform baseline | Purpose and runtime location | Owner / approved standard / lifecycle |
| --- | --- | --- | --- | --- |
| [Frontend / API / application / AI / platform / data / telemetry] | [Technology] | [Version / SLA baseline] | [Responsibility / namespace or project] | [Owner / reference] |

[Explain key technical choices, supported versions, shared platform inheritance and any service feature/upgrade constraints.]

### 2.2 Low-Level Design (LLD)

#### Detailed component and deployment design

Include the modules/services, container workloads and/or Foundry agent definitions, local and shared agents, internal interfaces, deployment topology, data stores, request flow and boundary controls. Show component responsibilities, runtime, version, dependency type (synchronous/asynchronous/data), deployment and environment-specific behavior. Include relevant technology details, interface contracts, configuration and failure behavior. Link the platform-approved infrastructure as code.

[Insert detailed LLD component diagram and deployment topology here.]

#### Runtime sequence and workflow design

Provide sequence diagrams for primary and critical alternate flows. Show the client request, authentication and authorization validation, orchestration/agent selection, model invocation, tool/retrieval calls, validation/business rules, approval checkpoints, data persistence, downstream integration, response and audit/telemetry. Illustrate timeout, retry, fallback, human review, abort, duplicate/replay and failure paths for consequential actions.

[Insert sequence diagram(s), orchestration/workflow state chart and relevant error paths.]

[Write the LLD processing logic, component/module responsibilities, inputs, outputs, state transitions, checks and failure handling. Explain how it satisfies the requirements.]

#### API, messaging and integration specification

| Interface / API or event ID | Direction / caller and consumer | Contract, version and purpose | Auth, constraints, timeout and errors | Delivery, retry and recovery | Owner / spec |
| --- | --- | --- | --- | --- | --- |
| [API / event] | [Producer / consumer] | [Endpoint, method, protocol, fields, schema] | [Roles, validation, error mapping] | [Sync/async; MQ ordering/DLQ/replay if relevant] | [Link] |

For APIs, attach the versioned OpenAPI or interface definition, request/response examples, field validations, authentication scopes and error codes. For events, include topics/queues, producers/consumers, message schema, delivery guarantees, ordering, retention, retries, dead-letter queue and replay procedure. Describe interoperability and compatibility expectations.

[Insert or link detailed API/event contracts and explain integration-specific behavior.]

### 2.3 AKS and Microsoft Foundry deployment topology

Complete the platform mapping for each environment. A namespace is a logical boundary. Determine required isolation from workload risk and platform policy, and justify additional isolation (node pools, cluster or separate resources) where appropriate.

| Environment / site | Subscription, resource group, AKS cluster | Namespace, workloads/services and deployment versions | Foundry resource, project and model/agent endpoint | Network and identity boundary | Platform/use-case owner |
| --- | --- | --- | --- | --- | --- |
| [DEV / AIT / TEST / BETA / PROD] | [Approved reference] | [Namespace / manifests] | [Endpoint/project / N/A] | [Service account / identity / route] | [Owner] |

**AKS design narrative:** Document namespace-per-use-case or departmental namespace model, container or workload type, image/digest, ports and service routing, ingress/egress and cross-namespace communications, service account/workload identity, RBAC and network policies, secrets/ConfigMaps, resource quotas/limits, node-pool placement, scaling, probes, pod disruption/availability and deployment failure handling. Identify which controls are inherited (with approved reference). Explain the isolation choice for departmental/shared agents and data.

[Describe AKS workload topology, namespace isolation, platform configuration and use-case-specific overrides.]

**Foundry design narrative:** Document resource/project structure, model deployments and endpoint routing, agent runtime (custom agent on AKS versus approved Foundry-managed capability, if used), registered connections, retrieval/knowledge/data stores, managed identities, network/private connectivity, shared gateway, content safety, tracing and deployment responsibility. Identify version and availability limitations of any selected service feature. Specify whether the agent runs in AKS or uses an approved Foundry-managed runtime.

[Describe the Foundry integration, project and model/agent deployment flow, identity and shared service dependencies.]

### 2.4 Business rules, decisions and deterministic controls

Describe authoritative business calculations, validations, workflow state transitions, policy boundaries and escalation. For AI-assisted and autonomous activities, explicitly state which decision is deterministic, which AI can recommend, who authorizes actions and which actual service enforces restrictions.

[Explain business rule implementation, decision authority, failure/abstention and human-review path.]

| Rule/control ID | Source, input/output and criticality | AI / human role | Enforcement point and failure behavior | Verification |
| --- | --- | --- | --- | --- |
| [RULE-###] | [Policy / calculation] | [Role] | [Validate / reject / refer / fallback] | [Test ID] |

### 2.5 Engineering design decisions (ADR)

Record significant choices with context, alternatives, rationale and trade-offs. Maintain a link to the full ADR register when it already exists.

| ADR ID / decision | Options considered | Selected approach and rationale | Trade-offs and risk | Status / owner / evidence |
| --- | --- | --- | --- | --- |
| [ADR-###] | [Alternatives] | [Rationale] | [Impact] | [Link] |

**Section completion checklist**

- [ ] HLD diagram and architecture narrative included, with user flow, departments, use-case boundaries, AKS/Foundry and trust zones.
- [ ] LLD components, sequence/workflow, interface contracts, failure paths and deterministic control points documented.
- [ ] Actual environments, use-case namespace(s), platform dependencies, owners, routing and identity boundary are identified.
- [ ] Architecture/reuse decisions, inherited controls and application-specific differences reviewed.

## 3. Data and AI Engineering Design

**Purpose:** Describe how the use case uses data, models, prompts, locally owned agents, shared agents and enterprise tools, with traceable design decisions and release versions.

**How to complete:** Provide a meaningful inventory and narrative. Complete the model and agent registers with one row per distinct model deployment or agent identity/version. Use case-specific agents are owned by this solution. Shared agents are reused components owned by a platform or another team; identify their service version and consumer contract. Add copies of the per-agent detail block for each newly designed or modified agent. Link approved shared-agent design records and specify the use-case integration/permissions instead of duplicating the entire shared design.

### 3.1 Data architecture and governance

**Data architecture and lifecycle:** Insert a data flow diagram illustrating sources, ingestion, transformations, stores, index/embedding path, retrieval, model/tool interactions, business records, audit and retention. For databases, attach the logical and physical model or schema with relationships, keys, indexing and transactions.

[Insert data flow/lineage and data model diagram here.]

[Explain data sources, mappings, validations, provenance and ownership, freshness, authorized use, privacy, data residency and classification, access boundaries, retention/archival/deletion, backups and reconciliation.]

| Dataset / enterprise source / store | Department and owner | Data purpose/classification | Schema/version/refresh | Access, quality, transformation and retention | Evidence |
| --- | --- | --- | --- | --- | --- |
| [Source or store] | [Owner] | [Train / test / retrieve / state / business] | [Version] | [Controls] | [Catalogue] |

**Training, fine-tuning and independent evaluation data (if applicable):** Describe dataset sources and rights, sampling/labeling, preprocessing, exclusions, bias/subgroup coverage, training/validation/holdout split, access and independence, leakage controls, version and sample-size rationale. Capture provider-managed limitations, model artifacts and experiment lineage. Explain quality evidence and who approves data use.

[Describe data preparation, training/fine-tuning and evaluation dataset governance, or state N/A rationale.]

### 3.2 AI capability and model design

Explain what AI is responsible for and how components cooperate (predictive ML, GenAI, RAG, agentic or hybrid). State why the selected approach fits the workflow. Include the expected quality, alternatives benchmarked, platform ownership, cost/latency and residual limitations.

[Write the AI design rationale and capability boundaries. Include model-selection comparison or link the approved evaluation.]

**Model inventory — repeat one row per distinct deployment**

| Model ID/name, provider and exact version | Purpose / modality | Foundry resource/project, deployment name/region or approved endpoint | Consuming agents/use cases | Parameters, quota, context and failure/fallback | Owner, model card and benchmark |
| --- | --- | --- | --- | --- | --- |
| [MODEL-###] | [Reasoning / embedding / vision / other] | [Resource / project / deployment] | [Agent IDs] | [Policy / alternate] | [Reference] |

Record model/service license, data processing and retention terms, intended uses, limitations, selected deployment version, approval, vendor-change/deprecation policy and any fine-tuning artifact or registry ID.

[Explain the model selection and provenance, service terms, deployment-specific limits and change/revalidation policy.]

### 3.3 Agent landscape, reuse and design counts

**Agent scope and count.** Identify all agents participating in the use case, including orchestration/routing roles, specialized agents and external/shared agents. Count unique agent IDs at the described release version. Count only agent identities; record models and deterministic tools independently. Report reusable shared instances once in the enterprise register, while identifying this use case's consumption.

| Metric | Value / method |
| --- | --- |
| Use-case-specific orchestrators / supervisor agents | [Count and IDs] |
| Other use-case-specific agents | [Count and IDs] |
| Shared agents consumed | [Count and IDs] |
| Total distinct agent IDs participating | [Count, release and register reference] |
| Distinct model deployments / agent tools | [Model count / tool count] |

Insert an agent interaction diagram showing entry orchestrator/router, each specialized or shared agent, collaboration topology and authorized tools. Label execution ownership, namespace/runtime, model endpoints, data access, decision/review points and cross-department/namespace dependencies. If an orchestration function is deterministic rather than agentic, identify it as a service.

[Insert agent orchestration and interaction diagram here.]

[Explain why this agent decomposition is appropriate, the selection/routing logic, sequential/parallel/handoff flows, collaboration, shared reuse, failure and termination behavior.]

**Agent inventory — repeat per participating agent**

| Agent ID/name, version and scope (local / shared) | Role and business purpose | Owner department/team and AKS namespace or Foundry runtime | Model deployment / prompt references | Allowed tools and data | Caller/consumer, output and oversight | Agent contract / evaluation |
| --- | --- | --- | --- | --- | --- | --- |
| [AGENT-###] | [Orchestrator / specialist] | [Department, runtime, namespace] | [MODEL-ID / prompt] | [Tools / dataset IDs] | [Caller, output, approval] | [Contract / report] |

### 3.4 Detailed design per agent (LLD)

Duplicate this block for each new or changed agent. For a reused shared agent, link its approved detailed design and complete the use-case-specific connection, configuration, use permissions and acceptance evidence.

#### Agent [ID / name] — Detailed design

- **Purpose and responsibility:** [Describe the bounded task and business outcome.]
- **Inputs/outputs:** [Define request, response schema, data classifications, validation and expected output.]
- **Runtime and ownership:** [Identify AKS workload, department/namespace or Foundry agent project/type/version, execution identity and versioned deployment.]
- **Model and configuration:** [Model deployment ID, prompt/system instruction reference, parameters, context assembly, policy and guardrail versions.]
- **Logic and orchestration:** [Describe steps, routing, action selection, state, memory lifetime/isolation, inter-agent handoff, termination and checkpoint behavior.]
- **Tools and data:** [Specify approved tool IDs, data sources and scopes, authorization and tool/API contracts.]
- **Decision rights:** [Clarify deterministic policy gates, human approval, abstention, override, escalation and prohibited actions.]
- **Resilience and safety:** [Describe timeouts, retries, budgets/step limits, fallback, idempotency, side-effect reconciliation and kill/disable behavior.]
- **Verification and observability:** [Link agent unit/behavior tests, safety and tool evaluation, regression criteria, trace fields and production metrics.]

[Insert the agent-specific sequence diagram, logic flow, prompt or schema reference and relevant design example.]

[Write the agent logic in detail, including exceptional paths and explanations of key implementation choices.]

### 3.5 Shared agents and cross-department reuse

Record the approved capability contract and service owner for every shared agent or shared AI service. Explain whether each consumer invokes the same instance, dedicated deployment or permitted variant. Justify runtime separation and sharing. Capture shared interfaces and version compatibility; permission checks must be scoped to the calling use case/user so shared capability never implicitly grants access to another department's information.

| Shared agent/service ID + version | Provider department, owner, namespace/project | Consumer department, use case, namespace | Request/response, action and data scope | Identity, routing and tenant isolation | SLA, capacity, change/rollback and evidence |
| --- | --- | --- | --- | --- | --- |
| [SHARED-###] | [Owner / location] | [Approved consumer] | [Contract / consent] | [Route / role / policy] | [SLO / compatibility / link] |

[Explain shared-agent governance, consumer onboarding, compatibility, dependency blast radius, service-level commitments, access entitlement, version promotion, coordinated change notification and incident ownership.]

### 3.6 Prompt, retrieval, tools and workflow controls

**Prompt and inference design**  
Document system and user input handling, prompt templates and ownership/version, grounding constraints, inference parameters/token limits, output schema, validation, uncertainty, appropriate refusal or abstention, and safe errors. Avoid including secrets or sensitive content.

[Describe prompt lifecycle, response contract and runtime safeguards.]

**RAG/knowledge design (where applicable)**  
Describe source governance/revisions, document ingestion/parsing, chunking, embedding model, vector/index configuration, retrieval/reranking, filtering, document-level access, grounding/citations, refresh/deletion, index rebuild, lineage and fallback.

[Insert RAG flow / retrieval architecture and explain knowledge security and freshness.]

**Tool/action catalogue**

| Tool ID, provider / API / protocol / version | Agent(s) and purpose | Inputs/outputs and allowed data/actions | Identity/permissions, human approval and policy validation | Timeout/limit, idempotency and recovery |
| --- | --- | --- | --- | --- |
| [TOOL-###] | [Agent IDs / task] | [Schema / scopes] | [Enforcement point] | [Controls] |

Include MCP, A2A or other agent communication protocols only where approved and used. Describe tool registration/trust, authorization at execution, tool data access, untrusted inputs/outputs and how effects are reconciled.

**Responsible AI and human oversight**  
Explain appropriate source transparency, user expectations and known limitations, fairness or subgroup evaluation where relevant, human training/review responsibilities and enforceable approval boundaries. Include actions when AI returns unsupported, inaccurate, malicious or uncertain outputs; describe safe escalation to approved manual workflow.

[Describe decision authority, oversight, rationale for autonomy, responsible AI checks and escalation.]

**Model/agent lifecycle**  
Document version management for models, prompts, agent definitions, tools, knowledge/index and policies, experiment/evaluation baselines, training or adaptation change control, review/revalidation, vendor changes/deprecation and decommissioning.

[Describe AI release/version lineage and re-evaluation/revalidation strategy.]

**Section completion checklist**

- [ ] Data architecture, source ownership, classifications, schema and lineage documented.
- [ ] All model deployments, versions, selection evidence and consuming agents identified.
- [ ] Agent counts, design details, agent interaction flow, local/shared scope and shared consumer agreements documented.
- [ ] Tools, prompts, retrieval, runtime state/memory, action authorization, human review, quality controls and relevant fallback paths defined.
- [ ] AI artifact versioning, approved changes and training/evaluation independence addressed as applicable.

## 4. Security, Compliance and Risk

**Purpose:** Identify and verify applicable controls that protect the system, data, regulated processes, users and connected services.

**How to fill:** Link the approved threat model, security architecture, privacy/supplier assessment and risk register. Summarize use-case-specific controls, inherited platform control coverage and outstanding findings. Add AI threat scenarios to the same threat model. Record applicable regulated-record and signature requirements and the formal authority responsible for their review.

### 4.1 Security architecture and inherited versus local controls

Insert the security architecture and identity flow. Show actors, gateway, use-case and shared-agent identities, AKS service accounts/RBAC and network policies, Foundry project/model/agent permissions, data stores, secrets, egress, private connectivity and any cross-namespace or cross-department access. Identify security enforcement points and justify the level of isolation based on intended use and risk.

[Insert security and trust-boundary diagram here.]

[Explain authentication, service and delegated identity, least privilege, access entitlements, MFA/token expiry where applicable, workload identity, scope and enforcement. Describe isolation, network policy, private connectivity/egress, encryption, secret/certificate storage, key handling and rotation.]

### 4.2 Data protection and regulated controls

Describe data classification, approved purpose, supplier/model processing and retention terms, residency, access minimization, DLP, secure logs, IP/license and privacy controls. Link applicable supplier/security/privacy assessment and record which enterprise controls are inherited, implemented by the use case or pending. Identify regulated records/e-signatures and evidence obligations if applicable.

[Describe data protection, applicable regulatory controls and approved inherited/local security decisions.]

### 4.3 Threat model and risk treatment

Link the approved threat model, mark trust boundaries, and describe assets/flows, attack path, mitigation, residual risk and owner. Cover spoofing, tampering, repudiation, disclosure, service denial, privilege escalation, injection, API/credential abuse and supply-chain vulnerabilities.

For AI and agentic design, also consider direct/indirect prompt injection and goal hijack, jailbreaks, retrieval/data/model poisoning, insecure output, model/tool supply chain, cross-tenant or cross-namespace leakage, memory/context poisoning, identity/delegation misuse, unsafe tools and code execution, inter-agent trust/cascading failure, runaway consumption and exploitation of human trust. Document how each applicable threat is verified in Section 6.

[Explain the relevant conventional and AI threat scenarios, attack paths, mitigating controls, and red-team/security test scope.]

| Threat / control ID | Asset / attack scenario and boundary | Impact / likelihood | Design mitigation / inherited control | Verification / residual risk / owner |
| --- | --- | --- | --- | --- |
| [TH-###] | [Threat] | [Assessment] | [Control] | [Evidence / owner] |

### 4.4 Logging and audit design

Describe what is captured for applications, agents, shared calls and model dependencies. Include actor, request/correlation ID, timestamp, operation/status/error, duration, version IDs, source references, tool actions, consent/review history where required and evidence for reconstruction. Specify prohibited sensitive content, redaction, data retention, regulated audit integrity, time synchronization, review and access.

[Describe the audit event and tracing design, records/retention controls and how an incident or business decision can be investigated.]

| Event / flow | Required fields and versions | Sensitive-data controls | Retention / access / review owner | Verification |
| --- | --- | --- | --- | --- |
| [Event] | [Fields / references] | [Redaction] | [Policy] | [Evidence] |

**Risk, technical debt and exception register**

Use the existing organizational register if present. Classify issue type, impact (including patient/product/data integrity where applicable), mitigation and residual risk. Document compensating controls, rationale, expiry and remediation for authorized exceptions.

| ID / type | Description / impact / risk level | Mitigation and verification | Residual risk / owner / due | Status / approval / expiry |
| --- | --- | --- | --- | --- |
| [RISK-### / DEBT-###] | [Scenario] | [Control / evidence] | [Risk decision] | [Reference] |

**Regulated use decision:** Quality/Compliance should assess whether this system supports a regulated process, whether AI is permitted for its intended use, and the required assurance/authorization. For example, the EU GMP Annex 22 consultation draft addresses certain static deterministic ML uses and proposes restrictions on probabilistic and generative AI in critical GMP workflows. It remains a draft proposal. Apply current applicable requirements and approved internal policy. [EU GMP Annex 11 index](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en), [Draft Annex 22 consultation text](https://health.ec.europa.eu/document/download/5f38a92d-bb8e-4264-8898-ea076e926db6_en?filename=mp_vol4_chap4_annex22_consultation_guideline_en.pdf)

**Section completion checklist**

- [ ] Identity flow, enterprise permissions, namespace/project isolation and shared-agent access controls described.
- [ ] Data protection, privacy, supplier, applicable compliance, logging and audit design documented.
- [ ] Conventional and AI threat scenarios assessed; controls, verification, residual risk and exception disposition identified.

## 5. Non-Functional and Reliability Design

**Purpose:** Define measurable performance, capacity, reliability, business-continuity and AI-quality expectations and their implementation.

**How to fill:** Agree risk- and workload-specific targets before testing with business/domain owners and engineering. Reference a performance plan or capacity model. Include the current process or approved release baseline where meaningful. Use Section 6 for the actual test/evaluation methods and results. The targets are determined by each use case.

### 5.1 Performance, capacity and reliability design narrative

Describe the expected real workload, customer response-time needs, standard and peak volumes, per-agent/tool call patterns, token consumption, queueing, application and model latency, dependencies and projected growth. Explain how the solution scales with other departmental workloads and shared agents (AKS requests/limits, namespace quotas, HPA, node capacity, model endpoint quotas, concurrency, timeouts and backpressure). Identify trade-offs between model quality, customer experience, cost and capacity.

[Describe workload assumptions, technical sizing and scaling design with benchmark/capacity references.]

### 5.2 Measurable NFR and AI quality targets

Agree specific requirements with the process owner and relevant domain experts. Use the table to record measurable values and link acceptance evidence, replacing undefined thresholds with agreed targets before testing.

| Attribute | What to define | Target / design / reference |
| --- | --- | --- |
| Performance | Avg/peak throughput (API TPS), concurrent users/jobs, P50/P95/P99 end-to-end latency, batch windows, inference time-to-first-token and completion time, streaming where applicable | [Target/design] |
| Capacity and scalability | CPU, memory, storage, DB/API connections, queue depth, normal/peak/headroom/max, horizontal/vertical scaling, thresholds, model provider quotas, token and concurrent agent limits | [Sizing and scaling model] |
| Availability and reliability | Availability/SLO, planned maintenance, critical dependency and regional availability, error budget where used, fault isolation, rate-limits, circuit breakers, bounded retries/backpressure | [Target/design] |
| Recovery and continuity | RTO, RPO, backup frequency, restore-validation/DR-test frequency, alternate approved model/process, business continuity and data reconciliation | [Objectives/design] |
| Errors, idempotency and state | Validation, dependency timeout, DB failure, service outage, quota, malformed/unsupported AI output, tool interruptions; retry conditions/limits, idempotency keys/retention, duplicate detection, replay and safe response/alert | [Failure-mode design] |
| AI quality and safety | Intended-use quality metrics, high-severity error/unsafe-action criteria, approved baseline, relevant subgroup performance, uncertainty/abstention and human-review effectiveness | [Approved thresholds] |
| Cost and resource use | Infrastructure/model/token/storage costs, cost per successful transaction/task, budget and workload ceilings, alert and usage limits | [Cost estimate/design] |
| Observability | Metrics (latency, TPS, errors, CPU/memory, queues, DB connections), trace context/ID/sampling, dependency retention; AI quality, retrieval freshness, model drift, guardrail, tool and human-review signals. Define warning/critical thresholds, severity and owners | [Monitoring specification/dashboard] |
| UX and compatibility | Accessible workflow, response progress, error clarity, supported platforms and compatibility expectations | [Acceptance criteria] |

### 5.3 Token economics and full use-case unit cost

**How to complete:** The AI Engineering Lead estimates and measures consumption per agent/model call and workflow, AI Ops/DevOps provides infrastructure and shared-service cost, and the Engineering Lead validates unit economics and budget with the Product Owner. Use current approved rates for the actual model, region, subscription, deployment/billing type and commercial agreement. Record a dated pricing reference. Compare estimated versus measured cost and the approved baseline together with task quality and latency.

**Workload and usage assumptions:** Identify typical and peak successful tasks, total attempted tasks, customer/department mix, requests per day/month, expected concurrent agent runs, calls to each model per run, input, cached input and output tokens, context expansion, retrieval content, tool results, conversation length, retries, fallback and multi-agent handoffs. Record typical, P95 and approved maximum token/step/time budgets. Include evaluations, red-team runs and other non-production consumption in environment budgets.

[Describe usage projections, demand scenarios, model call paths, agent execution limits and token budget assumptions.]

| Agent / workflow step and model deployment | Calls per attempted task (typical / peak / maximum) | Input tokens incl. cached subset | Output tokens incl. reasoning subset | Billing unit / rate / date | Estimated and measured cost per step |
| --- | --- | --- | --- | --- | --- |
| [Agent ID / MODEL-ID / purpose] | [Calls] | [Input / cache hit tokens] | [Output / reasoning tokens] | [Uncached / cached / output / unit rate] | [Cost / currency] |

For a token-metered model with rates per million tokens:

`Estimated model call cost = ((total input - cached input) × uncached input rate + cached input × cached input rate + total output × output rate) / 1,000,000`

Apply this only when the provider reports cached input as a subset and prices it separately. Account for differently billed reasoning, audio/image, embedding, provisioned throughput, reservations or per-call services using the actual billing rules. Avoid double-counting token subsets. Sum costs for all calls, including repeated, failed, cancelled where chargeable, and fallback calls. Include non-model services, allocated AKS/shared-agent costs, Foundry hosting compute, retrieval/indexing, storage, tools, monitoring and network charges.

| Cost item | Typical expected monthly usage | Unit rate / allocation method | Monthly estimate and actual | Owner / evidence |
| --- | --- | --- | --- | --- |
| [Model, embedding, tools, AKS, shared agent, storage, observability] | [Volume] | [Rate / allocation driver] | [Currency/value] | [Source / dashboard] |

**Cost per business outcome:** Define the unit, such as successful user task, completed business transaction or verified case resolution. Use total in-scope allocated costs for the period divided by verified successful outcomes. Also track cost per attempt, cost per agent run, tokens per attempt, success rate and budget utilization. Record assumptions for shared-platform chargeback/showback so shared costs are attributed once. Compare design alternatives against intended-use accuracy, safety, throughput and latency.

| Measure | Approved baseline or target | Actual during PT/beta | Production threshold / response |
| --- | --- | --- | --- |
| Input/output/cached tokens per attempted task and P95 | [Target] | [Measured] | [Threshold / limit] |
| Model/tool calls per agent run; max execution budget | [Target] | [Measured] | [Threshold / stop] |
| Cost per attempted task and successful business outcome | [Target] | [Measured] | [Threshold / investigation] |
| Monthly use-case / department budget and allocation | [Budget] | [Measured] | [Alert / owner] |
| Task quality and latency at the cost target | [Quality/SLO] | [Measured] | [Regression criterion] |

[Explain cost versus quality trade-offs, caching and routing/model choices, context and step limits, abuse protection, rate limiting, budgets and cost alerts, chargeback/showback, and the plan to remeasure after changes. Link approved cost model and billing/telemetry evidence.]

### 5.4 Resilience and failure handling

Explain the end-to-end availability strategy, dependency failure behavior, HA and degradation, duplicate actions, retries and recovery. For shared agents and model endpoints, describe failure isolation, rate limiting/quotas, fallback and request correlation. Document failure modes for persistent data/indexes, partial agent operations, unavailable downstream systems and re-entry after approval or retry.

[Describe safe failure, availability, recovery and idempotency design, with RTO/RPO and expected business state.]

For critical scenarios, link the failure-mode matrix showing detection, retries, safe state/fallback, alert and owner, business impact and verification.

| Scenario | Detection / retry policy | Safe state / fallback / duplicate handling | Owner / alert / test reference |
| --- | --- | --- | --- |
| [Provider/DB/network/AI/tool failure] | [Signal / bound] | [Recovery or escalation] | [Evidence link] |

**Section completion checklist**

- [ ] Customer-facing NFRs, AI quality requirements, model/tool demand, quotas and capacity targets defined.
- [ ] Shared platform scaling and service-level dependencies evaluated.
- [ ] Per-agent and workflow token economics, monthly budget, allocated cost and measured cost per successful task are approved and testable.
- [ ] Fault-tolerance, duplicate/partial action handling, observability and recovery objectives documented and testable.

## 6. Engineering Quality and Testing

**Purpose:** Establish evidence that the application and AI workflow meet requirements and risk controls, from development through AIT, validation and beta/business acceptance.

**How to fill:** This section is the test strategy and outcome summary. The detailed test scripts, automated reports, evaluation datasets, findings, defects and formal validation records should live in existing approved tools. Define test entry/exit, scope, acceptance criteria, responsible reviewers, data and candidate version before testing. Mark every applicable testing method as Planned, Passed, Failed or N/A with reason, evidence and owner.

### 6.1 Development approach and engineering quality gates

**Repository and implementation strategy**  
Explain the source structure across application/services, AI agents, prompts, evaluation datasets, configuration, infrastructure and reusable/shared components. Provide repository names, ownership/CODEOWNERS, branch strategy and PR/build process. Identify dependency/version controls, approved libraries and model/provider provenance. For shared agents, describe interface versioning, consumer regression and compatible release strategy.

[Describe repository structure, engineering workflow, branching, versioning and shared-agent development/maintenance approach. Include repository and build/pipeline references.]

**Artifact and configuration approach**  
Explain how each release is uniquely assembled, including source commit, packages/images, Helm or Kubernetes manifests, environment configuration/defaults/allowed values, runtime model deployment, prompts, agents, tool contracts, data/index versions and evaluation suite. Identify how secrets and environment differences are controlled. Link the controlled manifest in Section 7.

[Describe configuration baseline, release artifacts, environment promotion and change restrictions.]

**Quality gates — define and implement**

The engineering lead should document the gate and verify its outcome. For every required gate state the applicable policy, check, target, stage, responsible role and actual evidence. Use approved organizational thresholds (including critical defect/security limits) and define use-case-specific AI criteria before executing tests.

- [ ] Code review and approved branching/merge policies are enforced, with accountable reviewers and traceable work items.
- [ ] Repeatable build passes, including linting/static checks, coding standards, unit tests and agreed coverage criteria.
- [ ] Integration/API contract and database/event checks validate interfaces and compatibility.
- [ ] Source, dependency, image and infrastructure scanning, SAST/SCA/DAST and applicable SBOM/license checks pass required thresholds.
- [ ] Secrets/configuration checks and environment controls are verified.
- [ ] Model, agent, prompt, tool, knowledge/index, policy and evaluation artifacts are identified and versioned.
- [ ] Automated AI quality/evaluation regression gates pass applicable criteria; data, model, agent and consumer changes trigger relevant checks.
- [ ] Residual issues have approved dispositions, release blockers are resolved and evidence is retained.

| Gate and stage | Tool/check, required criterion or inherited policy | Owner | Actual result / evidence / disposition |
| --- | --- | --- | --- |
| [Build / code / AI / security check] | [Threshold / condition] | [Role] | [Pipeline/report] |

**Test strategy and environment**  
Describe planned verification stages (developer testing, AIT/SIT, formal QA/validation, performance, alpha/beta/UAT, deployment smoke and post-release checks), candidate versions, environments, entry/exit conditions, test scope and risk-based independence. Identify masked/synthetic or specifically authorized representative data, test credentials, dataset versions/holdouts, platform and shared agent versions, and realistic resource constraints.

[Write the integrated testing approach, AIT scope and environment/data strategy. Link detailed plans, suite/case catalogue, toolchain and requirements traceability.]

### 6.2 General and AI-specific testing coverage

The following testing methods form the applicability checklist. Summarize the approach and link execution evidence. A/B experiments compare variants against a hypothesis, shadow tests observe a candidate on mirrored or replayed input without returning its result to users, and canary releases control production exposure. All require approved scope and data handling.

| Testing method | What the team should document or verify | Status / owner / evidence |
| --- | --- | --- |
| Unit / component | Business rules, validation, calculations, modules and code paths | [Fill or link] |
| Integration / AIT / SIT | End-to-end integrated APIs, data, messaging, permissions, error handling and actual AI/services. Test each consuming department/client, namespace and shared-agent contract; verify approved cross-namespace routing and tenant isolation. Confirm internal AIT definition and entry criteria. | [Fill or link] |
| Functional regression and end-to-end | Supported workflows, negative/boundary cases, failure/retry, duplicates, downstream effects, accessibility and compatibility | [Fill or link] |
| Data and migration verification | Schema, data quality/mapping, reconciliation, access, index/source updates, migration and restore | [Fill or link] |
| Conventional security | Static/dynamic/dependency tests, authentication, authorization, isolation, vulnerability and penetration testing as applicable; remediation/retest | [Fill or link] |
| **AI evaluation / benchmarking** | Full model+application workflow against representative fixed datasets and explicit criteria; predictive quality, generation accuracy/grounding, RAG retrieval/citations, refusals, safety and relevant subgroups | [Fill or link] |
| **AI regression and robustness** | Compare candidate to approved baseline after model, prompt, retrieval, data, configuration, tool or provider changes; repeat stochastic trials, adversarial/edge inputs, ambiguous/out-of-scope cases, long-context limits and model failure. Cover local/shared-agent versions and dependent consumer journeys. | [Fill or link] |
| **AI red teaming** | Authorized scenario-driven adversarial exercises covering relevant OWASP LLM/agent risks; direct/indirect injection, jailbreaks, leakage, poisoning, unauthorized actions/delegation, unsafe code or tool use, multi-agent/memory manipulation, unbounded consumption. Document findings, mitigations, retest and residual risk. Use independent review according to risk. | [Fill or link] |
| **Agent/tool evaluation** | Task completion, tool selection/arguments, action correctness, service-side permission, approval/rejection, handoff/state/memory, loop/step limits, duplicate side effects, abort/recovery and human intervention | [Fill or link] |
| **Human-in-the-loop and safety testing** | Effective human review, source evidence, unsafe-output handling, approval gates, user override, escalation and user awareness of limitations | [Fill or link] |
| **A/B testing or controlled comparison** | Hypothesis, baseline/candidate versions, cohort, experiment authorization, primary and guardrail metrics, sample-size/duration rationale, success/stop criteria, outcomes/uncertainty. Use offline comparison if live exposure is inappropriate. | [Fill or link] |
| **Shadow testing / replay** | Candidate using approved representative or mirrored inputs; prevent candidate side effects and live decision influence, compare quality, latency, cost and errors; check data authorization | [Fill or link] |
| Performance and capacity | Load, stress, spike, concurrency, endurance/soak, peak workload, resource use, token consumption, rate limits and cost; compare with Section 5 targets | [Fill or link] |
| Resilience / chaos / DR | Dependency/model outage, network failures, failures mid-action, throttling, retry, fallback, backups, restoration, RTO/RPO and duplicate handling | [Fill or link] |
| Alpha / beta / UAT | Approved participants, data and environment, realistic scenarios and business acceptance, user training/feedback, stop criteria, defects and formal exit decision | [Fill or link] |
| Deployment verification | Environment and artifact consistency, migration validation, smoke tests, monitoring, rollback exercise and site-readiness evidence | [Fill or link] |

### 6.3 AI evaluation plan and acceptance record (where applicable)

Describe representative normal, rare, high-severity, adversarial and subgroup cases. Record the dataset version, test/holdout independence, sample size and coverage rationale, baseline, scoring rubric, statistical uncertainty and evaluator qualifications. If using an LLM evaluator, assess its reliability against domain-reviewed examples and review consequential failures with qualified people. Record full candidate manifest and execution context. Establish acceptance criteria before execution and document the handling of deviations.

| Evaluation ID / requirement | Metric and method | Approved acceptance threshold | Baseline / result / uncertainty | Evidence / reviewer / disposition |
| --- | --- | --- | --- | --- |
| [EVAL-###] | [e.g., groundedness / reviewer rubric] | [Agreed] | [Measured] | [Versioned report] |

**Select appropriate AI measures:** classification sensitivity/specificity, false-positive/negative rate or calibration for predictive ML; factually supported claim rate, completeness, relevance and task success for GenAI; retrieval recall/precision, citations and access isolation for RAG; correct tool calls, approvals, safe action and workflow completion for agents. Include refusal, severe errors, harmful behavior, bias/subgroup measures and cost as relevant. Establish risk-specific criteria for serious failures even when overall scores are strong.

### 6.4 Test results and readiness narrative

Explain the actual execution scope and baseline: which customer journeys and departments, environments, agents, shared dependencies, tool integrations, models, configuration and data were exercised. Summarize the outcomes against agreed functional, performance, AI quality, security and safety criteria. Discuss material deviations, uncertainty, known limitations, fixes, retests, user feedback and any residual limitations or open risks. Link the evidence and carry outstanding items into Section 8.

[Write the evaluation/test outcome analysis, release-blocking findings, final conclusions, reviewer disposition and evidence references.]

**Stage-specific readiness checklist**

- [ ] AIT entry conditions reviewed: implemented HLD/LLD, baseline versions, integrated components, environments/data, initial checks and planned tests.
- [ ] Functional, AI, security/red-team, performance, resilience and relevant comparative tests completed and traceable.
- [ ] Important shared-agent and cross-namespace/customer-journey interactions tested, including approved isolation and access controls.
- [ ] AI evaluation dataset, methods and metrics identified; results reviewed by the appropriate domain/technical owner.
- [ ] Beta/UAT acceptance, defects/deviations, remedial retesting and required independent/Quality review recorded.
- [ ] Candidate release is approved for the next authorized lifecycle gate.



## 7. Deployment and Operational Readiness

**Purpose:** Deliver an approved, recoverable production release with controlled site rollout and sustainable operations.

**How to fill:** Link the actual pipeline, infrastructure, deployment/migration plan, site checklist, dashboard and support runbooks. Define rollout waves and measurable go/no-go criteria for this use case. Record the current production configuration, baseline and responsible decision-makers. Use the same structure at each site or explicitly record site-specific differences.

### 7.1 Environment and deployment design

Describe how the release moves through DEV, AIT/SIT, testing/performance, beta/UAT and production. Include controlled build/promotion, versioned deployment manifests, approval gates and environment-specific identities, data, namespaces and Foundry projects or endpoints. Show ownership for the use-case workload and any shared agent/model service. Include deployment sequence, infrastructure changes, database DDL/DML and schema migration, data/index/embedding migration, compatibility, locks/downtime, backup and validation.

[Insert environment/pipeline/deployment sequence diagram.]

[Explain release promotion, environment configuration, AKS and Foundry deployment, shared-service compatibility and migration/validation plan.]

| Environment / stage | Purpose / entry and exit criteria | Namespace/cluster / Foundry project | Test data, candidate manifest and configuration | Promotion / required approval / evidence | Deployment / stage owner |
| --- | --- | --- | --- | --- | --- |
| DEV | Implementation, CI, unit/component and developer AI evaluation | [Runtime] | [Data / manifest] | [Pipeline/evidence] | [Owner] |
| AIT / SIT | Integrated candidate, API/agent/tool, data and dependency verification per internal AIT definition | [Runtime] | [Approved test data / manifest] | [Entry/exit decision] | [Owner] |
| PT (performance testing) | Representative load, latency, concurrency, quota, token cost, scalability and resilience benchmarks | [Runtime] | [Workload / manifest] | [PT report / gate] | [Owner] |
| UAT / beta | Authorized business/domain users, customer scenarios, acceptance, feedback, scoped pilot and stop criteria | [Runtime] | [Authorized data / manifest] | [UAT/beta decision] | [Owner] |
| PROD | Authorized site/cohort release, controlled change, smoke tests, rollout thresholds and operational handover | [Runtime] | [Production manifest] | [Release/change approval] | [Owner] |

### 7.2 Release manifest and customer rollout

Provide or link the release manifest that records application build/commit/image digest, package/dependency, schema/migration, IaC/config, Foundry model deployment/version, each local/shared agent and prompt/policy version, tool contract, index/embedding/source revision and evaluation suite/report. Specify the actual approved versions and runtime location of shared dependencies included in acceptance testing.

[Link the release manifest and summarize the changed components, dependencies and compatibility.]

Describe the authorized initial customer/department cohort and rollout wave, feature flags, canary or blue-green strategy when applicable, site readiness and integrations, user training and communication. Explain metrics, post-deployment smoke checks, known limitations, expansion and stop criteria. Ensure any experimental exposure complies with defined intended use and approval.

[Describe the site/department rollout strategy, customer communications, approval path and measurable adoption/quality criteria.]

**Rollout wave decision record**

| Site/cohort and release | Readiness / smoke test | Monitoring window and acceptance criteria | Stop / rollback criterion | Go/no-go owner and evidence |
| --- | --- | --- | --- | --- |
| [Site/wave] | [Check] | [Window / thresholds] | [Criterion] | [Decision] |

### 7.3 Rollback, recovery and operational ownership

**Rollback and DR.** Specify rollback or disable triggers for application error/latency, critical business failure, data integrity, security, AI quality and unsafe actions. Describe compatible prior version across app, agent/model, schema, prompt, tools, index and config. Include rollback steps, authorization, side-effect reconciliation and verification. Describe disaster recovery for application/DB, region/zone, shared agent/model unavailable, lost index/state and integration failure. Include RTO/RPO, detection, backup/restore frequency, tested recovery and alternate approved process.

[Write rollback/safe-disable and DR procedure or link approved runbooks together with use-case-specific triggers and compatible versions.]

**Operational support and customer service.** Identify L1/L2/L3, engineering, platform/network/database/security, vendor, process and domain owners, including shared-agent provider responsibility for incidents. Link runbooks for release/restart, dependency failure, database failure, queue backlog, key rotation, failover, scaling and reconciliation. Describe customer feedback/complaint handling, escalation, incident severity, containment/disable, corrective action/CAPA where applicable, notification and recovery.

[Describe support model, service ownership, escalation, customer feedback and incident response procedure.]

**Operational and LLMOps monitoring.** Explain centralized telemetry and distributed traces across gateway, namespace, use case, local/shared agents, models, tools and stores. Define version tags, health dashboards and alert thresholds/owners for latency, availability, errors, cost and capacity. Specify ongoing AI quality evaluation frequency and sampling, baseline, drift, source freshness, human overrides, tool authorization failures and production red-team/re-evaluation as appropriate. Define actions for degradation, change impact/revalidation, provider deprecation and controlled retirement.

[Describe production observability and quality monitoring, alert ownership, response, support and periodic lifecycle review.]

| Observability layer / signal | What to instrument and correlate | Threshold/cadence and scope | Dashboard/evidence | Owner / recovery action |
| --- | --- | --- | --- | --- |
| Application/API and customer journey | Request/transaction ID, task outcome, errors, P95/P99 latency, customer-facing SLO | [Target] | [Reference] | [Runbook] |
| AKS and infrastructure | Cluster, department/namespace, workload/pod, resource usage, autoscale, queue, network and availability | [Target] | [Reference] | [Runbook] |
| Agent and shared-agent workflow | Use-case ID, agent ID/version, parent/child trace, handoff, step count, tool calls, permissions, failure/timeout and outcome | [Target] | [Reference] | [Runbook] |
| Foundry/model/inference | Model deployment/version, inference latency, time to first token, errors/rate limits, input/output/cache tokens and cost | [Target] | [Reference] | [Runbook] |
| Data, RAG and retrieval | Source/index version, retrieval latency, freshness, permission and grounding/citation quality where measured | [Target] | [Reference] | [Runbook] |
| AI safety, quality and human oversight | Task success, evaluation results, drift, guardrail/refusal, unauthorized actions, human approval/override and escalation | [Target] | [Reference] | [Runbook] |
| Token and FinOps | Per-use-case/department/agent/run consumption, allocated spend, cost per successful task, budget/limit and cost anomaly | [Target] | [Reference] | [Runbook] |
| Audit and security | Required events, access and configuration/security violations, integrity/retention and authorized review | [Target] | [Reference] | [Runbook] |

[Describe the trace and metric collection stack (e.g., approved OpenTelemetry/Application Insights/Azure Monitor/Prometheus where used), correlation IDs, retention and redaction, dashboards and alert routing. Explain how a single customer request can be followed across the orchestrator, shared agent, model, tool and downstream service.]

**Section completion checklist**

- [ ] Approved release manifest, deployment sequence, site/namespace/project mappings and shared dependencies verified.
- [ ] Environment, pipeline, change approvals, data/schema/index migration and smoke testing validated.
- [ ] Measurable rollout criteria, client/department onboarding, rollback and DR validated with responsible owners.
- [ ] Support, customer feedback, incident response, monitoring and ongoing AI-quality review operational.

## 8. Governance and Engineering Sign-Off

**Purpose:** Keep the master EDD current and establish transparent engineering readiness, issue ownership and formal stage/release decisions.

**How to fill:** Reuse existing action/risk/change registers and approved sign-off process. The EDD summarizes status and references, with the detailed evidence held in the approved records. Do not record approval merely because a field is populated. Identify where evidence is pending and who owns its completion.

### A. Stage readiness and lifecycle decisions

| Review gate | Definition of readiness or completion | Status / owner / evidence |
| --- | --- | --- |
| Ready for development | Requirements/acceptance baseline, architecture, interfaces/events, data model, security design, NFRs, integration dependencies, environments/access/test data, AI intended use/model/evaluation approach and no blocking unresolved design items | [Decision / date] |
| Development complete / AIT entry | Implemented candidate design and version manifest, peer review/build/unit checks, integration contracts, environment/test data, risk controls, test/evaluation readiness and applicable approvals | [AIT entry decision] |
| Testing / validation exit | Required functional, integration, regression, security, AI/red-team, data/migration and recovery evidence, traceability and acceptable risk/defect disposition | [Test/validation record] |
| PT exit | Workload benchmark, latency/throughput/concurrency, quotas, token economics, resilience, approved NFR and defect disposition | [PT report / approval] |
| Beta / UAT exit | Business/domain acceptance and controlled pilot feedback, permitted use, quality/stop criteria and resolved release blockers | [Acceptance record / N/A] |
| Definition of done / production release | Automated build/quality/security checks; performance, integration and regression; deployment automation, migration, rollback, SBOM, monitoring/alerts, runbooks, tested DR, applicable AI evaluation, site readiness, accepted residual risks and as-built EDD | [Release go/no-go] |
| Post-release review | Production validation/smoke, quality/service/cost trends, drift, incidents, change-impact assessment and corrective actions, support handover | [Operational review] |

### B. Engineering readiness summary

| Readiness domain | Engineering owner | Status (Green / Amber / Red / N/A) | Evidence / open blocker |
| --- | --- | --- | --- |
| Requirements, architecture, API and integration | [Owner] | [Status] | [Link] |
| Data, AI behavior, oversight and quality | [Owner] | [Status] | [Link] |
| Security, privacy, compliance and risk | [Owner] | [Status] | [Link] |
| Testing, performance, resilience, validation | [Owner] | [Status] | [Link] |
| CI/CD, deployment, DR, observability and operations | [Owner] | [Status] | [Link] |
| Documentation, training and sign-off | [Owner] | [Status] | [Link] |

### C. Open items and formal review

| Issue ID | Open item, severity and affected gate | Owner / target date | Status / evidence |
| --- | --- | --- | --- |
| [ITEM-###] | [Description] | [Owner/date] | [Status] |

Complete the following review record for each submitted EDD baseline, using the assigned roles at the top of this template. The Engineering Lead confirms technical completeness, the Product Owner confirms business and acceptance readiness, and the Solution Architect conducts the final EDD review. Product Owner and Engineering Lead coordinate authorized production go/no-go in the applicable release workflow. Reference any required specialist or independent regulatory/validation approvals.

| Review stage / EDD version | Engineering Lead technical readiness | Product Owner business/acceptance readiness | Solution Architect final EDD review | Joint release decision (if applicable) / controlled evidence |
| --- | --- | --- | --- | --- |
| [Stage / version] | [Decision / date / evidence] | [Decision / date / evidence] | [Approved / rework / date / evidence] | [Decision / approval reference] |

### D. Controlled references and change history

Link the requirements, architecture, ADR, interface/API, data model, repository, CI/CD, risk/threat model, validation and test evidence, AI model/prompt/data/tool documentation, evaluation/red-team/experiment reports, operational and release runbooks, dashboards and formal approvals. Each reference should identify its version or baseline, owner and approved location.

| Artifact / reference | Version / owner | Approved location |
| --- | --- | --- |
| [Artifact name] | [Version / owner] | [Link] |

| EDD version / date | Author | Change, impacted components and reason | Impact assessment, verification and approval | Released version |
| --- | --- | --- | --- | --- |
| [Revision] | [Author] | [Design/model/prompt/tool/data/config change] | [Risk / revalidation link] | [Manifest] |

**Completion check:** All stage decisions, evidence links, outstanding risks and approvals are current for the candidate or as-built version.

### E. Template-maintainer reference — existing ATLAS EDD crosswalk

This table is for maintaining the master template and validating the consolidation. Delivery teams can reference the controlled master copy without populating this table per use case.

| Existing visible ATLAS section | Preserved in revised section |
| --- | --- |
| Document Information | 1 — Use Case Overview and Requirements |
| Design Summary | 1 and 2 — Overview, design summary and rationale |
| Scope | 1 — Scope, assumptions and dependencies |
| Requirements Traceability | 1 — Requirements traceability |
| System Context | 2 — Context and integrations |
| Application Architecture | 2 — Component and deployment design |
| Detailed Software Design | 2 — Implementation flow |
| Business Rules & Deterministic Controls | 2 — Authoritative business rules |
| API Design | 2 — Interface catalogue |
| Messaging / Event Design | 2 — Messaging and event contracts |
| Data Design | 3 — Data model, lineage and governance |
| Security Design | 4 — Security controls |
| Threat Model | 4 — Conventional and AI threats |
| Logging & Audit | 4 — Audit event and records design |
| Observability | 5 and 7 — Metrics, traces, alerts and operations |
| Non-Functional Requirements | 5 — Quality/availability/performance targets |
| Capacity & Sizing | 5 — Capacity, limits and scale |
| Error Handling | 5 — Failure behavior |
| Idempotency & Duplicate Handling | 5 — Duplicate and replay controls |
| Configuration Management | 6 and 7 — Design baseline and release manifest |
| Source Code & Repository Design | 6 — Source and quality checks |
| CI/CD Design | 6 and 7 — Quality gates and promotion |
| Database Deployment | 7 — Database/index migration |
| Rollback Strategy | 7 — Rollback and safe disable |
| Disaster Recovery | 5 and 7 — Objectives and recovery runbook |
| Operational Readiness | 7 — Support, monitoring and incidents |
| Risks, Technical Debt & Exceptions | 4 — Risk/exception/debt register |
| Engineering Design Decisions | 2 — ADR index |
| Open Items | 8 — Action tracking |
| Definition of Ready for Development | 8 — Readiness gate |
| Definition of Done for Release | 8 — Release completion gate |
| Engineering Readiness Checklist | 8 — Domain readiness summary |
| Engineering Sign-Off | 8 — Designated approvals |
| References | 8 — Controlled reference index |
| Change History | 8 — Design and change traceability |

**Source completeness:** Confirm the four unreadable/missing headings against the authoritative 39-section EDD before adopting this version. The 35 visible headings have been accounted for and their key fields consolidated. Exact source numbering is intentionally pending confirmation.

### F. Template-maintainer reference — standards and industry practices

The template incorporates established architecture principles, risk-based software assurance and present-day AI engineering practices. These public sources support the thematic alignment. Consult the full adopted standards, applicable laws and internal policy for specific requirements.

| Source | Applied to |
| --- | --- |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html), [arc42](https://arc42.org/overview/), [C4 Model](https://c4model.com/diagrams.html) | Concise architecture documents, views and design decisions |
| [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html), [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Lifecycle, quality requirements and assurance |
| [NIST AI RMF](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/), [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), [ISO/IEC 42001](https://www.iso.org/standard/42001), [ISO/IEC 23894](https://www.iso.org/standard/77304.html), [ISO/IEC 42005](https://www.iso.org/standard/42005) | AI risk, impact, data quality, evaluation, red teaming, monitoring, governance |
| [NIST SSDF](https://csrc.nist.gov/projects/ssdf), [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final), [OWASP ASVS](https://asvs.owasp.org/) | Secure development, application security and supply chain |
| [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/), [OWASP Agentic Applications Top 10](https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/) | Prompt injection, agent/tool threats, identity, data safeguards, adversarial assessment |
| [AKS multitenancy](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/aks), [AKS network security](https://learn.microsoft.com/en-us/azure/aks/network-policy-best-practices), [Microsoft Foundry architecture](https://learn.microsoft.com/en-us/azure/foundry/concepts/architecture), [Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) | Departmental namespace isolation, shared capabilities, workload identity, routing, model deployments, projects and agent lifecycle |
| [Azure AI workload architecture](https://learn.microsoft.com/en-us/azure/well-architected/ai/architecture-pattern), [Azure AI design principles](https://learn.microsoft.com/en-us/azure/well-architected/ai/design-principles), [Foundry observability](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability) | Model integration, architecture, AI evaluation, safety, monitoring and operations |
| [Azure model deployment](https://learn.microsoft.com/en-us/azure/machine-learning/concept-model-management-and-deployment), [Safe rollout](https://learn.microsoft.com/en-us/azure/machine-learning/how-to-safely-rollout-online-endpoints), [Google Cloud MLOps](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning/) | A/B tests, shadowing, controlled deployment, versioning and continuous model operations |
| [Microsoft Foundry cost optimization](https://learn.microsoft.com/en-us/azure/foundry/concepts/optimize-costs), [Foundry token estimation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-optimizer-costs), [FinOps unit economics](https://framework.finops.org/framework/capabilities/unit-economics/), [Azure workload and platform responsibilities](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/organize/) | Token cost measurement, unit economics, shared cost allocation and workload/platform role ownership |
| [FDA Computer Software Assurance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software), [FDA Part 11 guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/part-11-electronic-records-electronic-signatures-scope-and-application) | Risk-based testing and efficient evidence for applicable QMS/production software and records |
| [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), [EU GMP Annex 11 index](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en), [Draft Annex 22 consultation](https://health.ec.europa.eu/consultations/stakeholders-consultation-eudralex-volume-4-good-manufacturing-practice-guidelines-chapter-4-annex_en), [EMA AI reflection paper](https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf) | Applicable regulated AI, computerized systems, technical documentation and lifecycle controls |

