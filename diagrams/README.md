# Editable Mermaid diagrams

The `.mmd` files here are the sources. The Markdown pages contain matching Mermaid blocks for display on GitHub.

| Open the diagram on GitHub | Edit the source | Scope |
|---|---|---|
| [Enterprise tool map](../architecture/integration_architecture.md#tool-map) | [integration.mmd](integration.mmd) | Original integration proposal |
| [Requirement to evidence](../architecture/system_overview.md) | [system_overview.mmd](system_overview.mmd) | V10 |
| [Requirements, builds and runs](../architecture/database_erd.md#requirements-builds-and-runs) | [database_erd.mmd](database_erd.mmd) | Schema 12 |
| [Physical design and review](../architecture/database_erd.md#layouts-ecos-and-decisions) | [review_erd.mmd](review_erd.mmd) | Schema 12 |
| [Target platform](../architecture/integration_architecture.md#target-architecture) | [platform.mmd](platform.mmd) | Proposed |
| [Private data model](../integrations/README.md#private-data-model) | [integration_erd.mmd](integration_erd.mmd) | Proposed |
| [Event handling](../architecture/data_flow.md) | [data_flow.mmd](data_flow.mmd) | Proposed |
| [Agent review](../architecture/ai_agent_architecture.md) | [ai_agent_architecture.mmd](ai_agent_architecture.mmd) | Proposed |

## Update a diagram

Edit the source, run the following from the repository root, then review the source and Markdown diff together.

```sh
python3 tools/diagrams.py --write
python3 tools/diagrams.py
make check
```

Each block uses a `diagram: NAME` HTML comment, a fenced Mermaid block, and a closing `/diagram` comment. The synchronizer verifies source parity. Review rendering separately before publishing. The [V10 PDF](../reports/V10.0/README.md) is a historical snapshot and stays unchanged when a diagram evolves.
