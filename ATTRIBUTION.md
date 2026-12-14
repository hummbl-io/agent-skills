# Third-Party Upstream Licensing & Attribution

The HUMMBL Universal Agent Skills repository aggregates both original HUMMBL agent skills and permissively licensed developer guides from upstream hardware and AI platform vendors.

## NVIDIA Corporation
The following skills incorporate documentation and SDK reference material authored by NVIDIA Corporation:
- `accelerated-computing-cudf`
- `cudaq-guide`, `cudaq-importing`
- `holoscan-install-conda`, `holoscan-install-container`, `holoscan-install-debian`, `holoscan-install-source`, `holoscan-install-wheel`, `holoscan-setup`
- `nemotron-asr-finetune`, `nemotron-speech`, `nemotron-voice-agent-builder`

**License:** Creative Commons Attribution 4.0 International (CC-BY-4.0) and/or Apache License 2.0.
**Copyright:** © 2024-2026 NVIDIA Corporation. All rights reserved.

## Amazon Web Services
Skills prefixed with `aws-*` provide developer workflow harnesses for AWS SDK and services under Apache-2.0.
**Copyright:** © Amazon.com, Inc. or its affiliates. All rights reserved.

## Anthropic
The `docx`, `pdf`, `pptx` and `xlsx` skills are unmodified copies from
[anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills)
at commit `c82f95bc9d46711013adb11f692bcd915f559ce0`.

**License:** Apache License 2.0 (see `LICENSE.txt` in each skill folder).

## HUMMBL
All other skills, workflows, evaluation rubrics, and cognitive primitives are authored by HUMMBL.
**License:** Apache License 2.0 (see [LICENSE](LICENSE)).
**Copyright:** © 2026 Reuben Bowlby. All rights reserved.

### Base120 0.2.0

The refreshed `skills/base120` skill instructions (`SKILL.md`), verifier script
(`scripts/verify_reference.py`), and metadata are dual-licensed under
**MIT OR Apache-2.0**.

The bundled published Base120 corpus files (`references/operators.json` and
`references/canonical-registry.yaml`) are part of the public Apache-2.0 Work
published in [`hummbl-io/oss`](https://github.com/hummbl-io/oss/blob/main/docs/product/base120-corpus-distribution-decision.md)
(canonical operational disposition `oss#141`, architecture 3 — explicit public
corpus). No trade-secret claim applies to those published files; trademarks
remain reserved per `skills/base120/references/NOTICE`.

Its snapshot retains `LICENSE`, `LICENSE-MIT`, `LICENSE-APACHE`, and the
reconciled `NOTICE` in `skills/base120/references/`. `skills/base120/distribution.json`
records the exact file SHA-256 digests; `references/source.json` records the
upstream source revisions and corpus disposition pointer.
