# Technical red team

## Critical

None found in scoped code. The major risks are narrative overclaims.

## High

- Kujo and Muzzle explicitly disclaim sandbox status; Workcell is execution isolation, not universal security isolation.
- Sole Robert commit authorship in Kujo repos is not proof of sole design, line-by-line authorship, or adoption; Paperclip/TeamUpdraft history is mixed.
- Agency Loop is deterministic local demo evidence: scripted fix, static agent pack, PackWrite dry-run, no live provider/client.
- Muzzle output reduction is not token billing or dollars; cheaper-model equivalence is unmeasured.

## Medium

- `cargo test --lib` passed 775 tests/7 ignored, but the full workspace run was stopped at a generated-artifact test after the available run window.
- Recent 2026 releases and technical-preview labels limit operational-exposure claims.
- Chaining real tools in a demo does not prove every seam is first-class or failure-independent.
- Muzzle summary redaction does not make retained full logs safe to publish.

## Low

- Exact clean `team-ai-resources` HEAD should be recaptured before publication.
- Fixture-heavy direct interpreter runs emit warnings; use each repository's canonical test script for health claims.

Adversarial conclusion: this is a rapidly built, mostly single-author ecosystem with honest boundaries and strong local evidence tooling, but limited external adoption evidence and no verified model-economics outcome.
