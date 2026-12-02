# 功能集群 Context

每個功能集群在此目錄保留自身的已確認事實、來源追溯、責任邊界與待決事項；不得覆寫共同 `CONTEXT.md`。

## Managed direct-child partitions

This bounded index records partitions created or revised under the managed-artifact contract.
Legacy sibling migration is a separate, explicitly out-of-scope operation.

| Partition ID | Kind | Revision | SHA-256 | Lifecycle | Direct-child index |
| --- | --- | --- | --- | --- | --- |
| `CTX-PARTITION-ADAPTIVE-PROJECT-ORCHESTRATION` | `PARTITION_INDEX` | `REVISION_09` | `f8a615ba696db1196dd01c9932dea932ac8a2a0a3921addb6a98090a707133a1` | `ACTIVE` | [`adaptive-project-orchestration/README.md`](adaptive-project-orchestration/README.md) |
| `CTX-PARTITION-PLUGIN-ADOPTION-QUALITY` | `PARTITION_INDEX` | `REVISION_01` | `bc9564c192e229e0c637aa094f62761d1e8c62223cb23d38fd238361a3fe478e` | `SEALED / WA_01_UIX_01_TICKET_OPENING_AUTHORIZED` | [`plugin-adoption-quality/README.md`](plugin-adoption-quality/README.md) |
| `CTX-PARTITION-LOCAL-INSTALLER` | `PARTITION_INDEX` | `REVISION_03` | `74efa4c61676d7f202cd98f7ba1d641975ae57f11b5273d5efb6dcfbbdc96bc1` | `HISTORICAL` (was `SEALED / OWNER_APPROVED`; workflow-governance tickets 78 and 78b deleted the code it describes) | [`local-orchestration-installer/README.md`](local-orchestration-installer/README.md) |

The `plugin-distribution/` folder has no partition index. Its [`main.md`](plugin-distribution/main.md) is `HISTORICAL`: workflow-governance tickets 65, 66 and 78 deleted the code it describes. It is kept in place as history and is not edited.
