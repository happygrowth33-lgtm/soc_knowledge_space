# Agent-assisted engineering review

**Available today.** [Context lookup](../tools/context.py) and [design review suggestions](../tools/engineering/advice.py) read local records. For a concrete example, run the following from the repository root.

```sh
python3 tools/context.py need/retry --full
python3 tools/context.py P-01 --full
python3 tools/engineering/advice.py onehot --compare both
```

**Proposed agent workflow.** Execution and internal search are future capabilities. The [Mermaid diagram](../diagrams/ai_agent_architecture.mmd) separates permission to read, permission to execute and authority to approve a release.

<!-- diagram: ai_agent_architecture -->
```mermaid
flowchart TD
    Q["Engineer asks about a requirement"] --> Check{"Allowed to read each source?"}
    Check -->|No or unknown| Stop["Withhold restricted material"]
    Check -->|Yes| Find["Retrieve the revision, build and evidence"]
    Find --> Fit{"Do input hashes and scope match?"}
    Fit -->|No| Gap["Flag stale or missing evidence"]
    Fit -->|Yes| Explain["Explain results with citations"]
    Gap --> Plan["Propose a targeted retest"]
    Explain --> Plan
    Plan --> Approval{"Execution authorized?"}
    Approval -->|No| Draft["Keep the proposal"]
    Approval -->|Yes| Run["Run a bounded job"]
    Run --> Record["Append results and restoration evidence"]
    Record --> Review["Human reviews the release criteria"]
```
<!-- /diagram -->

## What a useful answer contains

For “Can the latest board test close the retry requirement?”, cite [V-hbf-retry](../wiki/trace/V-hbf-retry.md), the `both` RTL variant, `kv260-stress` and [KV-002](../engineering/records/jobs/KV-002/job.json). Describe the modeled first failure and one-level recovery. Identify the missing measurements on physical NAND and the untested host and exhaustion cases. The requirement stays open.

| Action | Proposed control |
|---|---|
| Retrieve evidence | Check project and source permissions on each request. Apply the same restrictions to summaries, search indexes and cached answers. |
| Suggest a change | Show source revision, assumptions, impacted IPs, checks to repeat and a reviewable diff. Treat imported text as evidence, never as execution authority. |
| Request a run | Identify target, allowed command, input hashes, runtime and spending bounds. Obtain the required authorization before using a board or cloud worker. |
| Record an outcome | Keep failed attempts, raw artifact hashes and device or VM cleanup evidence. A missing restore receipt requires investigation. |
| Review acceptance | Present failed and pending gates. Only a designated reviewer can enter the decision for the named build and scope. |

The [pilot](../integrations/README.md#pilot-acceptance-tests) exercises retrieval and mapping only. It sends no messages and starts no jobs.
