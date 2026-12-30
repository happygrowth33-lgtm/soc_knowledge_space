# How a change reaches the knowledge space

**Proposed read-only pilot.** The connector reads approved source records. A separate reviewer controls the export into Git. This is a design for future integrations. The [existing build ledger](../tools/engineering/ledger.py) remains the entry point for V10 build descriptors.

[Sequence diagram source](../diagrams/data_flow.mmd)　/　[Connector contracts](../integrations/README.md)　/　[Platform overview](integration_architecture.md)

<!-- diagram: data_flow -->
```mermaid
sequenceDiagram
    participant T as Source system
    participant C as Connector
    participant P as Private store
    participant R as Reviewer
    participant V as V10 inputs
    T->>C: Event or approved export
    C->>P: Register source and event key
    alt Duplicate delivery
        P-->>C: Return existing state
    else First delivery
        C->>T: Check access and fetch revision
        alt Access denied or unverified
            C->>P: Block lookup and downstream reuse
        else Allowed
            C->>P: Save revision and candidate links
            P->>R: Show changed fields and evidence
            alt Mapping and disclosure approved
                R->>V: Submit allowed fields for review
                V->>V: Validate, rebuild and publish
            else Unresolved or restricted
                R->>P: Preserve reason and hold export
            end
        end
    end
```
<!-- /diagram -->

## A firmware question about page replacement

**Recorded in V10.** The [F-01 change](../engineering/records/changes.json) concerns `hbf_rd_plane` and affects `need/read_status`. An earlier retry level could carry over after a page was replaced. The two focused tests, `host_repeats` and `host_new_data`, went from failure to success. Tag eviction and firmware compatibility during concurrent writes remain open. [Lesson L-01](../engineering/records/changes.json) is a draft. It recommends resetting stale retry state after replacement.

**Illustrative external handoff.** `REQ-42`, revision 7, and `SOC-214` below are fictional. They demonstrate how to connect the example to a private workflow without claiming that an actual enterprise ticket or chat exists.

| Step | Action | Trace left behind |
|---|---|---|
| 1. Capture | A firmware engineer selects a Cude message or email asking whether a replacement page should inherit the previous retry level. | Private source pointer, question and access policy |
| 2. Interpret | A reviewer maps Blanket `REQ-42` revision 7 to `need/read_status` and records the rationale at a specific Confluence page version. | Reviewed mapping, revision and acceptance test |
| 3. Implement | The owner links Jira `SOC-214` to a submitted Perforce change or GitLab merge request. | Source ID, synced revisions or commit and exact input hashes |
| 4. Verify | Jenkins runs matching scenarios on the two builds. Each attempt keeps its outcome, toolchain, test name and artifact hashes. | Build-specific receipts, including failures |
| 5. Review | The reviewer checks outstanding conditions and records a decision for the applicable scope. | Evidence links and residual risk, with independent approval states |
| 6. Revisit | If revision 8 changes the retry limit, compare its criteria and request relevant retests. | A new revision linked to prior evidence, with the earlier verdict preserved |

## Reverse lookup

Start with a failed job's controller, full job path and build number. Resolve its attempt and exact build. Trace the manifest back to the submitted change and issue, then show the requirement revision, approved rationale and missing checks. Return **unknown** for a missing join. A shared component name alone cannot establish a match.

For the existing database, run `python3 tools/context.py F-01 --full` to inspect affected requirements or use [the release query](database_erd.md#which-checks-still-prevent-release) with `F-01`. The live query stops at stored evidence. External IDs in this example stay outside the operational ledger.
