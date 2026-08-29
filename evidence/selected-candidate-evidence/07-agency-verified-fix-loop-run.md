# Agency Verified Fix Loop run

[Observed] Run `20260829T050034Z`, Kujo Workflows `5cb48b5c2b0a47a3406d0fd9542acdc4da4f1370`, Kujo `1.0.2`. This was a local PHP/JS/CSS fixture, deterministic scripted fix, and no live model/provider/client workload.

[Observed] The complete run produced **34 passing stages, 1 expected pre-fix failure, 1 warning, and 0 failed stages**. It generated Spec, context, Eval, Scout, Scent, static agent-pack, RunLedger, CaseFile, Lens, PatchBrief, ChangeBucket, ShipCheck, and client-handoff artifacts. Eval passed 6/6 checks. RunLedger ID: `2026-08-29-deterministic-fixture-northstar-mobile-promo-drawer-fix-001`.

| Stage | Classification |
|---|---|
| fixture bug/reset and fix | deterministic fixture/script |
| PHP server and Lens | real local service/browser execution |
| Spec/Eval/Scout/Scent/CaseFile/RunLedger/PatchBrief/ChangeBucket/ShipCheck | real local tool execution |
| agent pack | static pack assembly by default |
| PackWrite | dry-run warning; no live provider |
| production client impact | unsupported |

Classification: [Observed], Tier 3 for the local workflow run. The broader agency operating claim is only partially supported. A selected raw record set is included under `evidence/selected-candidate-evidence/agency/raw/`, including summary, Eval, RunLedger, Lens, ShipCheck, PatchBrief, and client handoff records.
