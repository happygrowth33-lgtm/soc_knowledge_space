# Proposed private integration design

[Tool ownership](../architecture/integration_architecture.md)　/　[Change example](../architecture/data_flow.md)　/　[Current V10 schema](../architecture/database_erd.md)　/　[Mermaid source](../diagrams/integration_erd.mmd)

The pilot should answer two questions. Which build and tests support this requirement revision? Which requirements are affected by this failed job? Use the same links in both directions.

## Private data model

These four proposed tables belong in a private integration service. Schema 12 remains unchanged. The diagram shows selected logical fields. Exact SQL types depend on the deployment.

<!-- diagram: integration_erd -->
```mermaid
erDiagram
    external_object ||--o{ object_link : maps
    external_object o|--o{ sync_event : resolves
    object_link ||--o{ decision_record : supports
    external_object {
        string object_id PK
        string instance
        string project
        string native_id
        string revision
        string source_uri
        string access_ref
    }
    object_link {
        string link_id PK
        string object_id FK
        string relation
        string target_type
        string target_id
        string review_state
    }
    sync_event {
        string event_key PK
        string object_id FK
        string payload_hash
        datetime occurred_at
        string state
    }
    decision_record {
        string decision_id PK
        string link_id FK
        string build_id
        string reviewer
        datetime reviewed_at
        string outcome
        string rationale
    }
```
<!-- /diagram -->

| Table | Identity and constraints |
|---|---|
| `external_object` | One immutable revision per source instance, project, object type, native ID and revision. Namespace the instance by provider and the native ID by object type. For an unversioned export use a digest of its normalized approved fields as the revision. Keep links and access references private. |
| `object_link` | One relationship per object revision, relation, target type and target ID. Validate the target against a pinned knowledge snapshot. Track `candidate`, `confirmed` or `rejected` with reviewer and time. Candidate links carry no coverage credit. |
| `sync_event` | Derive the key from the source instance and delivery ID. For polling use the source identity, revision and event kind. A pending event can lack an object until resolution. Record received time, event time, digest, outcome and diagnostic code. |
| `decision_record` | Bind a review to a confirmed mapping, the reviewed revision, evidence links and a named build when applicable. Keep reviewer, role, decision scope, UTC time, reason and any expiry. A correction references the earlier decision rather than editing it. |

## Map to the existing database

| External reference | Target | Required check |
|---|---|---|
| Blanket requirement revision | `requirement.id` | Match the IP and acceptance criteria. Keep the revision on the external object. |
| Confluence page version | `micro_architecture.id` or `eng_lesson.id` | Identify the actual section and approved design rationale. |
| Selected email or Cude message | `requirement.id` or `eng_eco.id` | Reviewer confirms relevance. Preserve the source access policy. |
| Jira issue | `eng_issue.id` or `eng_eco.id` | Match project, issue and affected scope. Never infer acceptance from a closed ticket. |
| Perforce or GitLab change | `rtl_version.id` | Match the full input manifest. Keep source-specific IDs in the private mapping. A changelist number cannot substitute for a Git commit in V10. |
| Jenkins job and result | `eng_build.id` and `eng_attempt.id` | Require the version, recipe, artifacts, test and run identity. Retain separate attempts for retries. |

The current [V10 importer](../tools/engineering/history.py) verifies specific KV260 and gate runs. Generalize its test recipes and fixed sample counts before importing unrelated jobs. The [build ledger](../tools/engineering/ledger.py) currently expects a Git base. A Perforce-only build needs a reviewed provenance extension or a reproducible Git mirror with a verified file manifest.

## Connector conventions

1. **Read narrowly.** Allowlist projects and record types. Collect only reviewer-selected correspondence. Use approved exports where the deployment cannot supply revision events. Exclude credentials, raw mailboxes, message bodies and private URLs from the shared repository.
2. **Deduplicate before applying.** Repeated deliveries with identical keys and digests return the existing outcome. Quarantine a reused key with a different digest. Retry transient failures with bounded backoff and reconcile from a durable cursor. Advance the cursor after the transaction commits.
3. **Preserve history.** Store late revisions without moving the current pointer backward. Resolve uncertain order against the original source. On deletion or lost permissions, suppress the record and derived content from retrieval and invalidate cached summaries. Apply the source retention policy to stored content.
4. **Review the export.** Validate identifiers and input hashes, allowlist fields and inspect a diff. Require explicit publication review even for confirmed mappings. Run `make check` and the applicable design synchronization check before publishing. Only authorized ECO evidence can enter the existing [decision ledger](../engineering/records/decisions.json).
5. **Recover without changing the source.** Pause the affected connector, isolate bad deliveries and replay from the last verified cursor after validation. A mistaken mapping needs a superseding review and re-evaluation of dependent claims. Keep the original failed attempts.

## Pilot acceptance tests

Start with [the K26-STRESS scope](../wiki/FPGA.md) covering `need/retry`, `nand/N29`, `need/read_status` and `NAND-BW-02`. These checks are proposed targets. The board results do not constitute an integration test.

| Exercise | Expected result |
|---|---|
| Link each IP to a reviewed external revision and issue | All four have an owner and a traceable source. Ambiguous matches remain in review. |
| Follow one failing job back to its inputs | Resolve attempt, build, exact file hashes, source revision and affected IPs, or explicitly identify each missing link. |
| Deliver one event twice and then an older revision | One applied change, no duplicate attempt, no rollback of the active revision. |
| Reuse an event ID with a changed payload | Quarantine the conflict for review. |
| Remove read access | A subsequent query returns no restricted source, title, excerpt or cached answer. |
| Close Jira and pass CI while a gate fails | Keep the failure visible. No automated requirement or release approval. |
| Inspect a staged public export | No internal addresses, ACLs, private messages, credentials or GCS bucket coordinates. |

Use the source service's own access rules and [validate permissions on every request](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). Write-back, notifications and compute execution remain outside the read-only pilot.
