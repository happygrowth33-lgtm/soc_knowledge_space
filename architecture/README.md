# SoC Knowledge Space architecture

[한국어 보고서](../reports/V10.0/SoC_Knowledge_Space_V10.pdf)　/　[도구 통합 설계](integration_architecture.md)　/　[Editable Mermaid sources](../diagrams/README.md)

## What V10 records today

| Question | Start here |
|---|---|
| Which evidence supports an IP requirement? | [System overview and a read retry example](system_overview.md) |
| How do I join RTL versions, firmware, builds, results and ECOs? | [V10 database relationships and executable SQL](database_erd.md) |
| Where can I check a board run or recover a P&R log? | [Engineering history and restoration](../wiki/Engineering.md) |

## Proposed integration

| Design question | Decision |
|---|---|
| Who owns each record? | [Tool map and target architecture](integration_architecture.md) |
| How should events, permissions and superseded revisions work? | [Data flow and worked change example](data_flow.md) |
| What should an agent be allowed to do? | [Agent responsibilities and review boundaries](ai_agent_architecture.md) |
| What would an implementation need? | [Private data model, connector contracts and pilot tests](../integrations/README.md) |

Start with the four requirements exercised by the latest board probe in the [V10 report](../reports/V10.0/README.md). The proposed connectors, private tables and job orchestration are design material. This publication preserves the current database and access settings.
