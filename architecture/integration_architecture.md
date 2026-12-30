# Integrating engineering tools with SoC Knowledge Space

**Design proposal.** Keep each team's system of record. Connect a requirement revision to the work, code and test evidence behind it. The first pilot would read approved records. No mail, chat, issue tracker, CI server or source control service is connected by this design.

[한국어 보고서 6–9쪽](../reports/V10.0/SoC_Knowledge_Space_V10.pdf)　/　[Current V10 model](system_overview.md)　/　[All Mermaid files](../diagrams/README.md)

## Tool map

[Original Mermaid source](../diagrams/integration.mmd)

<!-- diagram: integration -->
```mermaid
flowchart TD
    A[Email / Cude] --> K
    B[Confluence] --> K
    C[Blanket] --> K
    D[Jira] --> K
    E[Perforce / GitLab] --> K
    F[Jenkins] --> K

    K[SoC Knowledge Space]
    K --> DB[(Engineering DB)]
    K --> L[LLM Wiki]
    K --> G[Google Cloud Storage]
    K --> H[Development Dashboard]
    K --> I[AI Agent]

    I --> J[Simulation / FPGA / P&R]
    J --> DB
```
<!-- /diagram -->

This is the high-level proposal. Each arrow shows a relationship. Private conversations stay with their owners. The engineering database would receive selected references and reviewed facts, with separate permissions for search, publication and execution.

## Where to edit each kind of information

| Tool | Authoritative record | Key and integration path |
|---|---|---|
| Email | Customer request or technical correspondence | A reviewer selects a message. Record its account scope, Message-ID and authorized permalink. Preserve a question as a question. |
| Cude | Team discussion | Select a thread or message in its workspace. Retain the source ID and a proposed decision for review. |
| Confluence | Engineering rationale, alternatives, diagrams and lessons | Use the site, page ID and [specific page version](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-version/). Link the adopted revision of a design plan. |
| Blanket | Approved requirement wording and acceptance criteria | Pair project, native requirement ID and revision with the stable V10 IP key. A newer revision opens an impact review. |
| Jira | Owner, priority, issue state and ECO work | Use the site and immutable issue ID, with the current key for display. A [change notification](https://developer.atlassian.com/cloud/jira/platform/webhooks/) prompts a read of the authoritative issue. |
| Perforce | Submitted source change | Record server, depot or stream, [submitted changelist](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_describe.html) and the actual synced file revisions and hashes used for the build. |
| GitLab | Reviewed code change | Record project, merge request and actual checkout SHA. Reconcile [merge request events](https://docs.gitlab.com/user/project/integrations/webhook_events/) with the final tree. |
| Jenkins | Job executions and test reports | Bind controller, full job path and build number to a local attempt. Use [build metadata](https://www.jenkins.io/doc/book/using/remote-access-api/) and [JUnit results](https://www.jenkins.io/doc/pipeline/steps/junit/). Attach individual FPGA and P&R reports to the same manifest. |

**Deployment assumptions.** Cude and Blanket refer to the team's messenger and requirements manager. Their exact APIs, editions and export permissions still need confirmation. Start with a reviewed export or a manually supplied record if no supported API exists. The Atlassian references describe Cloud editions. Confirm the actual installation before selecting an adapter. Use the source control system that owns each component. A mixed checkout needs a manifest for every contributing repository or depot.

## Target architecture

[Platform Mermaid source](../diagrams/platform.mmd)

<!-- diagram: platform -->
```mermaid
flowchart TB
    User["Engineer or AI agent"] --> API["Engineering API"]
    API --> DB[("Private engineering DB")]
    API --> Search["Permission-aware search"]
    API --> Task["Reviewed development task"]
    Task --> Source["Perforce or GitLab"]
    Source --> CI["Jenkins"]
    CI --> Sim["Cloud simulation and formal checks"]
    CI --> Impl["Cloud synthesis and OpenROAD"]
    CI --> Board["KV260"]
    Sim --> Collector["Result collector"]
    Impl --> Collector
    Board --> Collector
    Collector --> DB
    Collector --> GCS[("Private GCS archive")]
    DB --> Export["Review and field allowlist"]
    Export --> Snapshot[("V10 SQLite snapshot")]
    Snapshot --> Views["Wiki and dashboards"]
```
<!-- /diagram -->

The target adds an API and a private store for concurrent work. Start the pilot with a private file or SQLite database and a reviewed export. Assess PostgreSQL when simultaneous ingestion requires it. The public repository would receive only fields approved for that audience. Existing GCS objects stay private.

| Status | Record it on | Meaning |
|---|---|---|
| Work complete | Jira issue | The assigned task is finished. |
| Test passed | Jenkins test and SoC attempt | A named test ran on a specific build with stated inputs. |
| Requirement approved | Blanket revision | An owner approved the requirement text and criteria. |
| Product acceptance | Requirement review | A reviewer checked implementation evidence against the applicable criteria. |
| ECO release | Named after-build and review scope | Gates, issues and an authorized decision determine release status. |

Follow [the F-01 example](data_flow.md), inspect the [four proposed tables and pilot tests](../integrations/README.md), or see [what a future agent may do](ai_agent_architecture.md).
