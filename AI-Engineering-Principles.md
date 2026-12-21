# AI Engineering Principles — Development to Production

[[_TOC_]]

| Document information | Details |
| --- | --- |
| Status | Draft for engineering team review |
| Version | 1.0 |
| Scope | AI application development, testing, deployment and production operations |
| Intended audience | Engineering, Architecture, QA, Validation, Security, DevOps, MLOps, LLMOps, Product and Operations |
| Document owner | To be assigned |
| Review cycle | To be agreed by the engineering leadership team |

## Lifecycle navigation

| [Development](#3-development-and-engineering-standards) | [Testing and Validation](#4-verification-testing-and-validation) | [Alpha and Beta](#5-alpha-and-beta-testing) | [Deployment](#6-deployment-and-production-rollout) | [Production Operations](#7-production-operations-and-continuous-improvement) |
| --- | --- | --- | --- | --- |

## 1. Purpose and scope

This document establishes a common engineering baseline for developing, testing, releasing and operating AI-enabled applications in regulated industries. It applies to predictive ML, generative AI, retrieval-augmented generation (RAG), copilot applications, AI agents, intelligent automation and third-party AI integrations.

Teams should incorporate these principles into their engineering backlog, Definition of Done, architecture reviews, test plans, CI/CD pipelines and release readiness assessments.

Each initiative should have an approved intended use, accountable business and technical owners, applicable regulatory requirements, risk assessment and measurable acceptance criteria. The depth of implementation, independent review, validation and evidence retention should be proportionate to the potential impact of system failure or misuse.

Where a principle is inapplicable, the team should record the rationale. Deviations from adopted standards should be assessed and approved by the relevant designated authority. Mandatory regulatory requirements must be satisfied.

This document is proposed for team review. Specific acceptance thresholds, tools, role assignments and required approvals should be agreed during adoption and recorded in the relevant engineering standards.

## 2. Engineering lifecycle

| Lifecycle stage | Primary activities | Expected outcome |
| --- | --- | --- |
| Development and design | Architecture, implementation, security, data, AI guardrails, source control, CI/CD | Traceable, maintainable and secure release candidate |
| Verification and testing | Functional, AI quality, security, performance, resilience and validation testing | Documented evidence against acceptance criteria |
| Alpha and beta | Controlled evaluation with engineering, domain experts and business users | Evidence of usability, fitness for intended use and release readiness |
| Deployment and rollout | Release approvals, controlled change, site readiness, phased deployment and rollback | Authorized and recoverable production release |
| Production operations | Observability, continuous evaluation, incidents, audit and revalidation | Sustained quality, availability, safety and compliance |

## 3. Development and engineering standards

### 01. Compliance by Design

**Principle** — Incorporate applicable regulatory, quality and governance requirements throughout the engineering lifecycle.

**Implementation expectations**

- Identify the intended use, intended users, regulated processes, jurisdictions and business impact.
- Determine applicable regulatory requirements with Quality, Compliance, Privacy and Security representatives.
- Translate requirements and risk controls into traceable Azure DevOps work items and acceptance criteria.
- Apply risk-based controls to development, evaluation, validation, release and production changes.
- Assess the impact of external AI providers, data processing and connected business systems.
- Record residual risks and obtain relevant review before exposing users to the system.

**Expected evidence**

- Intended-use and regulatory applicability assessment.
- AI risk register with assigned owners and mitigation measures.
- Traceable compliance requirements and review decisions.

### 02. Architecture Standardization

**Principle** — Design solutions using approved enterprise architecture patterns and well-defined interfaces.

**Implementation expectations**

- Document the application components, AI models, retrieval pipelines, agent tools, data stores and integration boundaries.
- Use approved cloud services, AI providers, infrastructure patterns and integration standards.
- Evaluate model suitability using accuracy, security, latency, cost, context limits and business constraints.
- Define authentication, authorization, tenancy, networking, data residency and failure-handling architecture.
- Evaluate vendor dependency, service availability, model retirement and migration strategies.
- Record important architecture decisions and rationale.

**Expected evidence**

- Solution architecture and data-flow diagrams.
- Architecture decision records (ADRs).
- Model selection assessment and architecture review.

### 03. Secure Development

**Principle** — Implement security controls at the application, AI, infrastructure and integration layers.

**Implementation expectations**

- Apply secure coding practices, threat modelling, dependency scanning and secret detection.
- Use managed identities or approved service identities with least-privilege permissions.
- Store and rotate credentials through an approved secrets management solution.
- Encrypt data during transmission and storage as required.
- Enforce authorization at backend services and tools, including document-level and tenant-level access.
- Treat user inputs, model outputs and retrieved content as untrusted inputs to downstream services.
- Validate structured output, parameters and tool calls before execution.

**Expected evidence**

- Threat model, security design review and vulnerability scan results.
- Access control matrix and identity configuration.
- Tracked remediation of relevant security findings.

### 04. Code Quality

**Principle** — Maintain readable, reviewable, testable and supportable engineering implementations.

**Implementation expectations**

- Follow approved language, formatting, error-handling and documentation conventions.
- Require peer review for changes to application code, AI logic and infrastructure definitions.
- Utilize static analysis, linting and appropriate automated unit tests.
- Establish component ownership and document complex logic and integration contracts.
- Review changes for security, reliability and performance implications.
- Track technical debt and defects using Azure Boards.

**Expected evidence**

- Pull request approvals and automated quality checks.
- Unit test reports and relevant static analysis results.
- Technical debt and defect work items.

### 05. Modularity and Reusability

**Principle** — Develop reusable components with clear responsibilities and stable contracts.

**Implementation expectations**

- Separate presentation, orchestration, AI inference, retrieval, data access and business rules where appropriate.
- Reuse approved enterprise authentication, logging, AI gateway, evaluation and integration capabilities.
- Define versioned APIs, data schemas and service contracts.
- Isolate model-provider-specific logic where abstraction provides meaningful portability.
- Define ownership, compatibility expectations and upgrade paths for shared components.

**Expected evidence**

- Component architecture and API contracts.
- Shared library or service references.
- Integration and compatibility test results.

### 06. Version Control

**Principle** — Make every deployed AI solution version identifiable and its changes traceable.

**Implementation expectations**

- Maintain application code, prompt templates, policies, infrastructure definitions and configurations in controlled repositories.
- Record model identifiers and versions, inference parameters, embeddings, retrieval configurations and agent tool versions.
- Maintain identifiers or controlled snapshots for evaluation datasets, knowledge sources and indexes where feasible.
- Tag release candidates and associate builds with approved changes.
- Capture externally managed dependencies and provider version limitations.
- Maintain a release manifest that identifies the deployed combination of components.

**Expected evidence**

- Repository history, pull requests, release tags and build identifiers.
- Model, prompt, data and configuration version records.
- Release manifest and dependency inventory.

### 07. Data Governance and Integrity

**Principle** — Maintain trustworthy, appropriately authorized and traceable data throughout AI workflows.

**Implementation expectations**

- Classify data and identify approved sources, access permissions, retention periods and processing locations.
- Establish provenance, lineage, quality checks and ownership for training, retrieval and evaluation data.
- Apply data minimization, masking, anonymization or pseudonymization where appropriate.
- Maintain access controls when ingesting, indexing and retrieving enterprise content.
- Define procedures for source correction, deletion, expiration and knowledge-base refresh.
- Prevent sensitive data exposure in prompts, logs, telemetry and non-production environments.
- Assess dataset coverage, representativeness and potential leakage between training and test datasets.

**Expected evidence**

- Data inventory, classification and lineage documentation.
- Access control and data quality test results.
- Approved data handling and retention arrangements.

### 08. Responsible AI and Guardrails

**Principle** — Control AI behavior within approved use cases and defined risk boundaries.

**Implementation expectations**

- Define supported tasks, prohibited actions, known limitations and foreseeable misuse.
- Validate inputs, enforce response schemas and apply relevant output safety and quality controls.
- Use approved knowledge sources and capture supporting citations when relevant to the task.
- Define abstention, clarification or escalation behavior for unsupported or uncertain requests.
- Evaluate fairness and harmful outcomes for relevant user groups and operating contexts.
- Implement authorized tool lists, scoped identities, execution budgets and action limits for AI agents.
- Protect against malicious instructions, unauthorized data retrieval and unsafe downstream actions.

**Expected evidence**

- AI behavior specification and guardrail configurations.
- Guardrail effectiveness and adversarial evaluation reports.
- Documented limitations and residual-risk decisions.

### 09. Human Oversight

**Principle** — Enable proportionate human supervision of AI-generated recommendations and actions.

**Implementation expectations**

- Identify decisions and actions that require human review or authorization based on risk and applicable requirements.
- Present appropriate source evidence, limitations and context to reviewers.
- Support approval, rejection, correction, override and escalation workflows.
- Enforce approvals at the service or workflow layer before consequential actions occur.
- Define reviewer responsibilities, authority, training and contingency procedures.
- Record review decisions and their relationship to the relevant AI output.

**Expected evidence**

- Human oversight and approval workflow design.
- Access, approval, override and escalation test results.
- Reviewer responsibilities and relevant decision records.

### 10. Environment Segregation

**Principle** — Maintain controlled separation between development, test, staging and production environments.

**Implementation expectations**

- Configure separate identities, credentials, access controls and infrastructure according to environment requirements.
- Use synthetic, masked or specifically approved data outside production.
- Enable environment-specific quotas, integrations, endpoints and settings through controlled configuration.
- Maintain production-representative staging environments for meaningful evaluation.
- Restrict production modification to authorized release and operational processes.
- Verify configuration differences and prevent environment-specific secrets from being committed to source control.

**Expected evidence**

- Environment inventory and access control matrix.
- Configuration baselines and infrastructure definitions.
- Data-use approvals and deployment access records.

### 11. CI/CD and Automation

**Principle** — Build repeatable, traceable and controlled delivery pipelines.

**Implementation expectations**

- Use Azure DevOps Pipelines or approved equivalent tooling for builds, packaging and deployment.
- Automate code quality checks, unit tests, security scans and relevant AI regression evaluations.
- Promote identifiable build artifacts through controlled environments.
- Configure approval gates according to release risk and environment.
- Capture test results, build logs, artifact identifiers and deployment history.
- Apply infrastructure-as-code and configuration automation where supported.
- Protect pipeline identities and service connections, and restrict release permissions.

**Expected evidence**

- Version-controlled pipeline definitions.
- Automated build, scan and test reports.
- Deployment approvals, artifact provenance and release history.

**Development exit criteria**

- [ ] Scope, architecture and risk controls reviewed.
- [ ] Code, model, prompt, data and configuration versions identified.
- [ ] Required peer reviews and automated checks passed.
- [ ] Environment and access controls verified.
- [ ] Release candidate available for controlled testing.

## 4. Verification, testing and validation

### 12. Functional Testing

**Principle** — Verify that the complete application meets its functional requirements.

**Implementation expectations**

- Execute unit, integration, API contract, end-to-end, regression and negative tests.
- Verify input validation, business rules, workflow transitions and error handling.
- Cover authorization scenarios, boundary conditions, malformed responses and unavailable dependencies.
- Test retries and concurrent transactions for duplicate execution or inconsistent state.
- Link each relevant requirement to test cases and execution evidence.
- Re-execute impacted regression tests following changes.

**Expected evidence**

- Test plan and requirements-linked test cases.
- Automated and manual execution results.
- Defect records and regression test report.

### 13. AI Evaluation and Testing

**Principle** — Measure AI system behavior using representative, repeatable evaluations.

**Implementation expectations**

- Build version-controlled evaluation datasets using realistic scenarios, domain expert inputs and challenging cases.
- Define appropriate metrics for the intended use, including accuracy, relevance, groundedness, hallucinations, completeness and task success.
- For RAG, evaluate retrieval quality, document authorization, citation accuracy and answer grounding.
- For agents, evaluate tool selection, permission enforcement, action correctness, multi-step completion and recovery.
- For predictive models, evaluate relevant classification, calibration, error and subgroup performance.
- Account for stochastic behavior using repeated runs and appropriate statistical uncertainty.
- Combine automated metrics with qualified human review for consequential outputs. Validate automated AI judges before relying on their scores.
- Establish baseline, release thresholds and regression tolerances before evaluation.

**Expected evidence**

- Versioned evaluation datasets, scoring criteria and evaluation methods.
- Baseline and candidate model or application evaluation reports.
- Domain expert assessment and documented limitations.

### 14. Security Testing

**Principle** — Validate that security boundaries remain effective under conventional and AI-specific attacks.

**Implementation expectations**

- Perform static and dynamic security testing, dependency scanning and penetration testing as applicable.
- Test direct and indirect prompt injection, jailbreaks, data leakage and unauthorized document retrieval.
- Test insecure output handling, tool-call manipulation and attempts to exceed authorized agent capabilities.
- Verify cross-user and cross-tenant isolation, privilege boundaries and authentication controls.
- Evaluate supply-chain risks associated with models, SDKs, dependencies and external AI services.
- Track remediation and retest findings. Obtain authorized residual-risk disposition according to policy.

**Expected evidence**

- Security test plan, vulnerability and penetration test reports.
- AI adversarial testing evidence.
- Remediation and risk disposition records.

### 15. Performance Testing

**Principle** — Demonstrate that the solution meets approved response-time, throughput and workload expectations.

**Implementation expectations**

- Define the expected workload, user concurrency, request mix, document sizes, AI context lengths and peak demand.
- Measure end-to-end latency, including P50, P95 and P99, as applicable.
- Execute load, stress, spike, soak and concurrency tests in a representative environment.
- Measure AI time to first token, completion time, throughput, token consumption and rate-limit behavior where applicable.
- Evaluate both successful transactions and degraded conditions.
- Record test configurations, workload characteristics, bottlenecks and performance improvements.
- Determine acceptance targets according to the business workflow and risk.

**Expected evidence**

- Performance test strategy and workload model.
- Benchmark and capacity results against approved thresholds.
- Remediation and performance retest reports.

### 16. Scalability Engineering

**Principle** — Design and validate capacity for anticipated growth in users, data, traffic and AI executions.

**Implementation expectations**

- Estimate peak concurrency, model token rates, API request limits, storage and compute requirements.
- Define scaling policies and evaluate horizontal or vertical scaling where applicable.
- Implement controlled queuing, throttling, backpressure and resource limits.
- Validate third-party model quotas and regional capacity.
- Test large document collections, parallel agent workflows and data growth where relevant.
- Define capacity alerts and a process for increasing capacity before limits affect service.

**Expected evidence**

- Capacity plan and scaling configurations.
- Load and scaling test results.
- Provider quota and capacity monitoring records.

### 17. Reliability and Resilience

**Principle** — Maintain safe and predictable behavior during failures and degradation.

**Implementation expectations**

- Identify critical dependencies and single points of failure.
- Apply bounded retries, timeouts, circuit breakers and idempotency controls where applicable.
- Define appropriate fallback, abstention, escalation or manual business continuity procedures.
- Prevent duplicated or partially completed business actions during retries and recovery.
- Test provider outages, slow services, unavailable data stores and interrupted agent workflows.
- Validate that alternate models or workflows satisfy applicable acceptance criteria before activation.

**Expected evidence**

- Dependency and failure-mode assessment.
- Resilience, failover and recovery test results.
- Documented fallback and escalation procedures.

### 18. Cost Optimization

**Principle** — Maintain predictable and sustainable AI operating costs.

**Implementation expectations**

- Estimate model, token, retrieval, storage, network, monitoring and infrastructure costs.
- Benchmark approved models for cost, quality and latency against the intended workload.
- Apply caching only where authorization, freshness and data isolation permit it.
- Optimize context size, batching, retrieval and inference parameters while preserving approved quality.
- Implement token limits, agent execution limits, cost alerts and workload quotas.
- Track cost per transaction, completed task or business workflow.

**Expected evidence**

- Cost estimate and approved operating budget.
- Benchmark results and cost projections.
- Cost dashboards, usage limits and alerts.

### 19. Verification and Validation

**Principle** — Establish documented confidence that the solution meets specified requirements and intended use.

**Implementation expectations**

- Establish the validation approach based on intended use, regulatory applicability and risk.
- Trace functional, non-functional, AI-specific and risk-control requirements to implementation and test evidence.
- Define acceptance thresholds, test methods, representative data and expected outcomes before execution.
- Verify the integrated system configuration and user workflows against the intended production context.
- Document deviations, unsuccessful tests, corrective actions and retesting.
- Obtain independent review and Quality or Validation approval when required.
- Maintain controlled evidence according to applicable retention and record-integrity requirements.

**Expected evidence**

- Validation strategy or plan and requirements traceability matrix.
- Verification and validation test evidence.
- Deviation records, validation summary and applicable approvals.

**Testing exit criteria**

- [ ] Applicable functional, AI, security and performance acceptance criteria met.
- [ ] Risk controls verified and relevant test evidence retained.
- [ ] Release-blocking defects resolved and retested.
- [ ] Capacity, reliability and recovery expectations demonstrated.
- [ ] Validation review completed as required for the next stage.

## 5. Alpha and beta testing

### 20. Alpha and Beta Testing

**Principle** — Evaluate the release candidate in controlled, realistic business scenarios before wider adoption.

| Area | Alpha testing | Beta testing |
| --- | --- | --- |
| Participants | Engineering, QA and domain experts | Authorized business users and operational representatives |
| Environment | Controlled test environment | Approved production-representative or limited pilot environment |
| Focus | Correctness, usability and early defect discovery | Realistic workflows, user experience, AI quality and operational readiness |
| Monitoring | Test execution and defect tracking | Quality, usage, security, feedback and service health |
| Entry criteria | Traceable, testable release candidate | Risk-reviewed candidate with defined beta scope and acceptance criteria |
| Exit criteria | Critical alpha findings resolved | Beta acceptance criteria satisfied and release readiness assessed |

**Implementation expectations**

- Define the scope, participants, permitted workflows, duration and exit criteria of each testing phase.
- Use representative scenarios and approved data access arrangements.
- Communicate AI capabilities, limitations, escalation and feedback procedures.
- Establish human review requirements and stop criteria for safety, security or quality concerns.
- Capture structured feedback, failed tasks, usability issues and unanticipated AI behavior.
- Track configuration changes and evaluate their impact on completed test evidence.

**Expected evidence**

- Alpha and beta testing plans and participant scope.
- User feedback, execution results and performance metrics.
- Beta exit report and readiness decision.

### 21. Defect and Feedback Management

**Principle** — Convert test findings and user feedback into traceable and prioritized engineering actions.

**Implementation expectations**

- Capture defects and AI evaluation failures in Azure Boards using reproducible steps, relevant versions and expected behavior.
- Classify defects by severity, business impact, security implications and regulatory relevance.
- Protect confidential data when attaching logs, prompts, screenshots or AI responses.
- Assign owners, target resolution dates and remediation actions.
- Retest fixes and execute related regression evaluations.
- Retain documented decisions for deferred issues where such deferral is permissible.
- Identify recurring issues and address their underlying causes.

**Expected evidence**

- Defect and feedback backlog.
- Triage decisions, resolution records and linked pull requests.
- Retest evidence and outstanding issue disposition.

**Beta exit criteria**

- [ ] Approved use cases and user acceptance criteria evaluated.
- [ ] Critical defects and unacceptable risks addressed.
- [ ] User feedback and outstanding limitations reviewed.
- [ ] Performance and operational findings assessed.
- [ ] Beta exit decision and production readiness actions documented.

## 6. Deployment and production rollout

### 22. Production Readiness Assessment

**Principle** — Confirm that the release and its operating environment are ready for authorized production use.

**Implementation expectations**

- Review the release manifest, test results, validation evidence, residual risks and known limitations.
- Verify production configuration, access controls, secrets, networking and integrations.
- Confirm capacity, observability, alert routing and support ownership.
- Verify operational documentation, escalation procedures, user training and communication.
- Confirm backup, recovery and rollback arrangements.
- Assess each production site's process differences, integrations, data, regulatory requirements and support readiness.
- Record the go/no-go decision and required approvals.

**Expected evidence**

- Production readiness checklist and go/no-go record.
- Site readiness and operational handover documentation.
- Approved release manifest and relevant sign-offs.

### 23. Change and Release Management

**Principle** — Maintain authorization, traceability and impact assessment for production changes.

**Implementation expectations**

- Create a change record describing scope, risk, affected components, expected impact and implementation plan.
- Include changes to models, prompts, retrieval indexes, knowledge sources, agent tools, policies and infrastructure.
- Assess the impact on validated workflows and determine required regression testing or revalidation.
- Preserve a link between work items, pull requests, builds, release artifacts and approvals.
- Communicate release changes, limitations and operational implications to affected stakeholders.
- Follow the applicable emergency change process for urgent fixes and complete required retrospective review.
- Track provider-managed changes and model retirement announcements.

**Expected evidence**

- Change record, impact assessment and release notes.
- Linked build, test, validation and approval evidence.
- Deployment history and configuration baseline.

### 24. Progressive Deployment

**Principle** — Control production exposure and expand rollout based on verified results.

**Implementation expectations**

- Select a rollout strategy appropriate to the application's architecture, intended use and risk.
- Use shadow execution, pilot users, feature flags, canary releases or phased production-site rollout where appropriate.
- Authorize shadow-mode data processing and prevent shadow outputs from triggering consequential business actions.
- Define rollout cohorts, monitoring duration, acceptance thresholds, expansion criteria and stop conditions.
- Perform smoke tests and verify model access, knowledge sources, integrations and permissions after deployment.
- Review operational and AI quality metrics before expanding to additional users or sites.
- Pause, disable or roll back when approved release thresholds are breached.

**Expected evidence**

- Rollout plan, cohort and site readiness assessment.
- Smoke test results and monitoring records.
- Wave-by-wave go/no-go decisions.

### 25. Rollback and Disaster Recovery

**Principle** — Enable safe restoration of service and continuity of regulated business processes.

**Implementation expectations**

- Define rollback triggers, responsibilities, decision authority and recovery procedures.
- Identify the approved prior combination of application, model, prompt, data index, tool and configuration versions.
- Evaluate database migrations, data compatibility and outstanding agent actions.
- Define reconciliation or authorized compensation procedures for business actions already executed.
- Establish appropriate recovery time objectives (RTO), recovery point objectives (RPO) and backup procedures.
- Exercise recovery, restoration and business continuity processes in representative conditions.
- Document alternate or manual operating procedures during service interruptions.

**Expected evidence**

- Rollback, backup and disaster recovery plans.
- Recovery drill results against approved RTO and RPO.
- Data reconciliation and restoration verification records.

**Production release criteria**

- [ ] Release candidate and its dependencies uniquely identified.
- [ ] Required testing, validation and security reviews completed.
- [ ] Change record and production/site readiness reviewed.
- [ ] Monitoring, alerts, rollback and support procedures verified.
- [ ] Required go/no-go approvals obtained.
- [ ] Post-deployment smoke checks and rollout monitoring planned.

## 7. Production operations and continuous improvement

### 26. Observability and Monitoring

**Principle** — Maintain visibility into the end-to-end health and behavior of production AI services.

**Implementation expectations**

- Implement structured logs, metrics and distributed tracing using approved monitoring tools.
- Capture transaction correlation identifiers across application, inference, retrieval and tool execution.
- Monitor service availability, latency, errors, throughput, quotas and infrastructure health.
- Include deployed model, prompt and configuration identifiers in appropriate telemetry.
- Mask confidential information and apply authorized access, retention and deletion controls to operational logs.
- Configure actionable alerts, alert ownership and escalation procedures.
- Establish dashboards and service-level objectives appropriate to the application.

**Expected evidence**

- Production dashboards and alert rule configurations.
- Telemetry design, access and retention controls.
- Alert response and monitoring verification results.

### 27. Continuous AI Quality Monitoring

**Principle** — Monitor the quality and risk of AI behavior throughout production use.

**Implementation expectations**

- Track relevant task success, factual accuracy, groundedness, hallucinations, refusal behavior and guardrail violations.
- Monitor model/data drift, retrieval quality, knowledge freshness and performance across relevant user groups.
- Use authorized sampling, domain expert review and representative evaluation suites to assess production quality.
- Compare trends with approved baseline and release thresholds.
- Investigate degradation following provider, model, prompt, data or workflow changes.
- Escalate significant deterioration and apply approved fallback, feature suspension or revalidation procedures.

**Expected evidence**

- AI quality monitoring plan and baseline report.
- Evaluation dashboards, trend reports and sampled review findings.
- Quality investigations and documented actions.

### 28. Auditability and Traceability

**Principle** — Preserve appropriate evidence of engineering changes and consequential AI activities.

**Implementation expectations**

- Maintain links across requirements, risk controls, implementation, test evidence, releases and deployments.
- Record relevant actor identity, timestamp, deployed version, transaction identifiers, source references, tool actions and review decisions.
- Determine what input/output evidence must be retained based on applicable requirements, privacy, security and intended use.
- Preserve regulated audit records with appropriate integrity, access, retention and retrieval controls.
- Enable investigation of incidents and reconstruction of relevant decision context, including known AI variability.
- Periodically verify the completeness, usability and integrity of audit evidence.

**Expected evidence**

- Traceability records and audit record specification.
- Audit log access and integrity verification.
- Retention arrangements and retrieval test results.

### 29. Incident and Problem Management

**Principle** — Respond promptly to AI failures, security events, quality issues and operational disruptions.

**Implementation expectations**

- Define incident categories, severity levels, detection mechanisms and accountable response teams.
- Include AI-specific incident scenarios such as harmful or misleading outputs, unauthorized automation, sensitive data exposure and model degradation.
- Establish procedures to triage, contain, disable affected capabilities, preserve evidence and restore service safely.
- Assess business, customer, quality and regulatory impact with relevant stakeholders.
- Follow applicable incident reporting and notification obligations.
- Perform root-cause analysis, corrective actions and preventive actions where applicable.
- Validate remediation and capture lessons learned.

**Expected evidence**

- Incident response runbooks and escalation contacts.
- Incident records, root-cause analysis and remediation evidence.
- Corrective and preventive action records where applicable.

### 30. Continuous Improvement and Revalidation

**Principle** — Improve AI capabilities through controlled, evidence-based lifecycle management.

**Implementation expectations**

- Review production quality, user feedback, incidents, security findings, performance, adoption and operating cost.
- Prioritize improvements based on business benefit and risk.
- Assess changes to models, prompts, data sources, retrieval pipelines, tools, infrastructure and intended use.
- Determine the required regression evaluation, security assessment, validation and approval before promotion.
- Maintain evaluation baselines as business workflows and representative datasets evolve.
- Manage end-of-life, migration and decommissioning of obsolete models and services.
- Update engineering standards, runbooks and training from operational findings.

**Expected evidence**

- Improvement backlog and periodic system health reviews.
- Change impact and revalidation records.
- Updated evaluation baselines, operational documentation and release evidence.

**Operational review criteria**

- [ ] Service health, quality and cost reviewed against approved objectives.
- [ ] Incidents, defects and emerging risks assessed.
- [ ] Provider and model changes reviewed.
- [ ] Audit records and operational controls remain effective.
- [ ] Improvements and revalidation actions tracked to completion.

## 8. Common acceptance measures

Each system should agree its metrics, measurement methods, thresholds, owners and review cadence before testing and production release. Targets depend on intended use, business criticality and risk.

| Area | Example measures |
| --- | --- |
| Functional quality | Requirement coverage, test pass rate, open defects by severity |
| AI quality | Task success, accuracy, groundedness, unsupported claim rate, retrieval precision/recall |
| Human oversight | Approval workflow success, escalation rate, unauthorized action count |
| Security | Unresolved findings by severity, authorization test results, guardrail bypass rate |
| Performance | P95/P99 latency, throughput, concurrency, error rate |
| Reliability | Availability, recovery time, duplicate or incomplete action rate |
| Cost | Token usage, cost per successful task, budget utilization |
| User acceptance | Task completion, user satisfaction, feedback severity |
| Audit and validation | Traceability coverage, evidence completeness, required review completion |

Teams should record the evaluation population, sample size, data version, test conditions and applicable uncertainty. Aggregate quality measures should be supplemented with risk-specific failure measures where consequential errors could otherwise be hidden.

## 9. Azure DevOps implementation and ownership

| Azure DevOps capability | Recommended usage |
| --- | --- |
| Wiki | Principles, detailed standards, architecture, runbooks and team guidance |
| Boards | Features, user stories, engineering tasks, defects, risk mitigation and compliance requirements |
| Repos | Source code, prompts, pipeline definitions, architecture decisions, evaluation definitions and infrastructure code |
| Pull Requests | Peer review, quality checks and traceability to work items |
| Pipelines | Automated builds, tests, security checks, AI evaluations and release promotion |
| Test Plans | Test suites, requirements coverage, UAT, validation evidence and defect tracking |
| Environments | Deployment history, approvals and controlled production releases |
| Artifacts | Versioned release packages and approved dependencies |
| Dashboards | Delivery health, defects, validation progress and operational reporting via approved integrations |

Use approved evidence repositories and access controls for regulated records or sensitive data. Azure DevOps links can reference those records.

### Proposed ownership for team review

| Role | Primary responsibility |
| --- | --- |
| Product and business owner | Intended use, business requirements, acceptance and adoption |
| Architecture | Architecture design, approved patterns, dependency and decision review |
| Engineering / AI Engineering | Implementation, model and prompt configuration, evaluation and remediation |
| QA / Validation | Test strategy, independent verification as appropriate, traceability and validation evidence |
| Security / Privacy | Security and privacy risk assessment, controls and security review |
| Quality / Compliance | Regulatory applicability, quality oversight and required approvals |
| DevOps / MLOps / LLMOps | Pipelines, release controls, environment management and AI lifecycle operations |
| SRE / Production Support | Service monitoring, incidents, continuity and operational health |
| Release authority | Go/no-go decisions and authorization in accordance with existing governance |

### Definition of Done for engineering work items

- [ ] Acceptance criteria satisfied and work item linked to the implementation.
- [ ] Relevant risk, security, privacy and data controls implemented.
- [ ] Peer review and applicable automated checks completed.
- [ ] Functional and AI regression evaluations passed against approved thresholds.
- [ ] Relevant test evidence, documentation and version records updated.
- [ ] Operational impact and deployment requirements assessed.
- [ ] Required reviews and approvals recorded.

## 10. Team detailing and adoption

### Applying the principles to each use case

| Step | What the team does | Where to capture it |
| --- | --- | --- |
| Understand the workflow | Define intended use, users, approved data, potential harm and measurable success. | Epic and intended-use document |
| Assess applicability | Review all 30 principles, assess risk and document exclusions with rationale. | Risk assessment and adoption record |
| Plan engineering work | Convert each applicable principle into tasks with owners and acceptance criteria. | Azure Boards |
| Implement controls | Build controls into the workflow, application, infrastructure and pipelines. | Repos, ADRs and pull requests |
| Prove effectiveness | Run representative tests and link the results to work items. | Test Plans and Pipelines |
| Review readiness | Review verified controls, unresolved issues and stage approvals. | Release readiness assessment |
| Sustain controls | Monitor real use, investigate degradation and reassess significant changes. | Operations and improvement backlog |

**Illustrative use case — Quality SOP assistant**

- Intended use — Retrieve approved procedures and summarize relevant instructions for authorized employees.
- Principle 07 — Verify document-level access, source freshness, lineage and approved ingestion.
- Principle 13 — Create a domain-reviewed evaluation suite covering factual accuracy, traceable citations and unsupported questions.
- Principle 14 — Test malicious instructions in retrieved documents and unauthorized document requests.
- Principle 19 — Trace requirements and risk controls to test evidence and review.
- Principle 24 — Pilot with authorized users, review agreed quality measures and expand only after approval.
- Principle 27 — Monitor groundedness, source freshness, user feedback and quality degradation.

For every applicable principle, capture the implementation work item, acceptance criteria, owner, verification evidence, status and review decision.


Engineering leads should use this document as the common baseline and agree the detailed, actionable standards for each principle.

| Item to define | Team input |
| --- | --- |
| Principle identifier and title | Reference the principle in this document |
| Accountable owner | Role or designated individual |
| Detailed implementation standard | Agreed technologies, configurations and engineering procedures |
| Applicability and risk level | Applicable systems and required assurance level |
| Automation approach | Pipeline checks, tooling and monitoring |
| Acceptance criteria | Measurable thresholds or required outcomes |
| Evidence | Required records and location |
| Review and approval | Designated reviewer or decision authority |
| Exceptions | Rationale, owner, approval and review date |
| Adoption backlog | Work items, priority and target delivery |

Track adoption in Azure Boards. Review and agree this baseline with Engineering, Architecture, Security, QA, Validation, Quality and Operations before adopting it as organizational policy.

## 11. Reference frameworks

Applicable legal and sector-specific requirements should be confirmed for each initiative. These references provide engineering and governance guidance.

- [NIST AI Risk Management Framework](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- [NIST Generative AI Profile (AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [NIST Secure Software Development Framework (SSDF)](https://csrc.nist.gov/projects/ssdf)
- [ISO/IEC 42001 — AI Management Systems](https://www.iso.org/standard/42001)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [EU Artificial Intelligence Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- [FDA Computer Software Assurance for Production and Quality Management System Software](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software)
- [Federal Reserve SR 26-2 — Revised Guidance on Model Risk Management](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm)
