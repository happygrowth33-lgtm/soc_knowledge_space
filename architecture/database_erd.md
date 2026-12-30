# V10 database relationships

These diagrams show selected keys and relationships from [schema.sql](../db/schema.sql) and [engineering.sql](../db/engineering.sql). Use `requirement.id` such as `need/retry` for joins. The display node `IP-hbf-retry` is stored separately in `requirement.ip`. The [private integration tables](../integrations/README.md) are a proposal outside this schema.

## Requirements, builds and runs

[Mermaid source](../diagrams/database_erd.mmd)

<!-- diagram: database_erd -->
```mermaid
erDiagram
    requirement ||--o{ ma_allocation : plans
    ma_allocation }o--|| micro_architecture : assigns
    requirement ||--o{ register_link : configures
    register_link }o--|| register : identifies
    requirement ||--o{ rtl_requirement : traces
    rtl_requirement }o--|| rtl_version : references
    rtl_version ||--o{ rtl_file : lists
    rtl_version ||--o{ rtl_build : identifies
    rtl_build |o--|| eng_build : configures
    requirement ||--o{ eng_build_scope : covers
    eng_build_scope }o--|| eng_build : targets
    eng_build ||--o{ eng_attempt : records
    eng_build ||--o{ eng_storage_link : references
    eng_storage_link }o--|| eng_archive : locates
    eng_archive ||--o{ eng_member : contains
    requirement {
        string id PK
        string ip
    }
    rtl_version {
        string id PK
        string base_commit
    }
    rtl_build {
        string build PK,FK
        string version FK
    }
    eng_build {
        string id PK
        string stage
    }
    eng_attempt {
        string id PK
        string build FK
        string outcome
    }
```
<!-- /diagram -->

A path through `rtl_requirement` means a version is related to the IP. A row in `eng_build_scope` specifically identifies a build for that IP. Use the latter to select attempts. This avoids assigning every result from a shared RTL version to every associated IP.

### Which builds tested this requirement?

Run the queries against [db/soc.sqlite](../db/soc.sqlite). Each result below represents one recorded attempt for the requested IP.

```sql
SELECT s.requirement, h.label AS rtl, h.build, h.inputs_vs_snapshot,
       a.id AS attempt, a.platform, a.outcome, a.restored
FROM eng_build_scope AS s
JOIN eng_history AS h ON h.build = s.build
JOIN eng_attempt AS a ON a.build = s.build
WHERE s.requirement = 'need/retry'
ORDER BY a.started, a.id;
```

The [V10 snapshot](../reports/V10.0/README.md) includes the failed `KV-001` attempt, its successful rerun `KV-002` and the cloud replay `GC-001`. Earlier measurements are also available through `requirement_run` and `fpga_evidence`. Count distinct IPs through `eng_release_trace` when reporting coverage.

## Layouts, ECOs and decisions

[Mermaid source](../diagrams/review_erd.mmd)

<!-- diagram: review_erd -->
```mermaid
erDiagram
    eng_build ||--o| eng_layout : implements
    eng_layout ||--o{ eng_corner : measures
    eng_corner |o--|| physical_trial : reports
    eng_build ||--o{ eng_eco : before
    eng_build ||--o{ eng_eco : after
    eng_eco ||--o{ eng_impact : affects
    eng_impact }o--|| requirement : identifies
    eng_eco ||--o{ eng_gate : checks
    eng_eco ||--o{ eng_issue : tracks
    eng_eco ||--o{ eng_decision : receives
    eng_eco ||--o{ eng_lesson : informs
    eng_eco {
        string id PK
        string before_id FK
        string after_id FK
    }
    eng_decision {
        string eco FK
        string build FK
        string outcome
    }
```
<!-- /diagram -->

An engineering change order (ECO) compares two builds of the same block. Its checks and release decisions are bound to the after-build through a composite key. A lesson is a proposed preventive action until its review state changes.

### Which checks still prevent release?

```sql
SELECT r.eco, r.build, r.status, g.criterion, g.result, g.evidence
FROM eng_review AS r
JOIN eng_gate AS g ON g.eco = r.eco AND g.build = r.build
WHERE r.eco = 'P-01' AND g.result <> 'pass'
ORDER BY g.result, g.criterion;
```

At V10 the two setup checks fail. Equivalence and the power comparison are pending. See [the full review policy](../engineering/policies/review.json) and [corner comparisons](../db/engineering_queries.sql). Each route can have several corners. Count a routed layout once, even if its timing is checked twice.
