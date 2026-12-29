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

## Copied skills

The skills below are copied from other authors' public repositories, in full or
in large part. They keep their original authors and licenses.

- **Same** means the instructions match the original at the commit shown.
- **Differs** means they don't match it word for word. Either the copy was
  edited here, or the original has changed since it was copied.
- Every skill in these tables was changed here in one way: its header has
  fields added for this catalog, including `author` and `source`.

### Copied from NVIDIA

**License:** see each skill's `license` field. NVIDIA licenses its documentation
and skills under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) and
its source code under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
**Copyright:** © 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.

Source: [NVIDIA/skills](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d) at commit `6082b69f5fc93f713e7a5a59f6a54708e34bb82d`.

| Skill | Original | Text |
|:---|:---|:---|
| `data-designer` | [`skills/data-designer`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/data-designer) | Differs |
| `deepstream-generate-pipeline` | [`skills/deepstream-generate-pipeline`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/deepstream-generate-pipeline) | Same |
| `doca-aes-gcm` | [`plugins/nvidia-doca/skills/doca-aes-gcm`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-aes-gcm) | Differs |
| `doca-argp` | [`plugins/nvidia-doca/skills/doca-argp`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-argp) | Differs |
| `doca-bare-metal-deployment` | [`plugins/nvidia-doca/skills/doca-bare-metal-deployment`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-bare-metal-deployment) | Differs |
| `doca-bench` | [`plugins/nvidia-doca/skills/doca-bench`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-bench) | Differs |
| `doca-bf3-deployment` | [`plugins/nvidia-doca/skills/doca-bf3-deployment`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-bf3-deployment) | Differs |
| `doca-caps` | [`plugins/nvidia-doca/skills/doca-caps`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-caps) | Differs |
| `doca-comch` | [`plugins/nvidia-doca/skills/doca-comch`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-comch) | Differs |
| `doca-comm-channel-admin` | [`plugins/nvidia-doca/skills/doca-comm-channel-admin`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-comm-channel-admin) | Differs |
| `doca-common` | [`plugins/nvidia-doca/skills/doca-common`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-common) | Differs |
| `doca-compress` | [`plugins/nvidia-doca/skills/doca-compress`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-compress) | Differs |
| `doca-container-deployment` | [`plugins/nvidia-doca/skills/doca-container-deployment`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-container-deployment) | Differs |
| `doca-debug` | [`plugins/nvidia-doca/skills/doca-debug`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-debug) | Differs |
| `doca-devemu` | [`plugins/nvidia-doca/skills/doca-devemu`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-devemu) | Differs |
| `doca-dma` | [`plugins/nvidia-doca/skills/doca-dma`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-dma) | Differs |
| `doca-dpdk-bridge` | [`plugins/nvidia-doca/skills/doca-dpdk-bridge`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-dpdk-bridge) | Differs |
| `doca-erasure-coding` | [`plugins/nvidia-doca/skills/doca-erasure-coding`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-erasure-coding) | Differs |
| `doca-eth` | [`plugins/nvidia-doca/skills/doca-eth`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-eth) | Differs |
| `doca-firefly` | [`plugins/nvidia-doca/skills/doca-firefly`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-firefly) | Differs |
| `doca-flow` | [`plugins/nvidia-doca/skills/doca-flow`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-flow) | Differs |
| `doca-gpunetio` | [`plugins/nvidia-doca/skills/doca-gpunetio`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-gpunetio) | Differs |
| `doca-mgmt` | [`plugins/nvidia-doca/skills/doca-mgmt`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-mgmt) | Differs |
| `doca-pcc-counters` | [`plugins/nvidia-doca/skills/doca-pcc-counters`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-pcc-counters) | Differs |
| `doca-programming-guide` | [`plugins/nvidia-doca/skills/doca-programming-guide`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-programming-guide) | Differs |
| `doca-public-knowledge-map` | [`plugins/nvidia-doca/skills/doca-public-knowledge-map`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-public-knowledge-map) | Differs |
| `doca-rdma` | [`plugins/nvidia-doca/skills/doca-rdma`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-rdma) | Differs |
| `doca-rmax` | [`plugins/nvidia-doca/skills/doca-rmax`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-rmax) | Differs |
| `doca-setup` | [`plugins/nvidia-doca/skills/doca-setup`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-setup) | Differs |
| `doca-sha` | [`plugins/nvidia-doca/skills/doca-sha`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-sha) | Differs |
| `doca-socket-relay` | [`plugins/nvidia-doca/skills/doca-socket-relay`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-socket-relay) | Differs |
| `doca-sta` | [`plugins/nvidia-doca/skills/doca-sta`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-sta) | Differs |
| `doca-telemetry-exporter` | [`plugins/nvidia-doca/skills/doca-telemetry-exporter`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-telemetry-exporter) | Differs |
| `doca-upgrade` | [`plugins/nvidia-doca/skills/doca-upgrade`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-upgrade) | Differs |
| `doca-version` | [`plugins/nvidia-doca/skills/doca-version`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-doca/skills/doca-version) | Differs |
| `kermt-add-cmim-pretrain` | [`plugins/nvidia-bionemo/skills/kermt-add-cmim-pretrain`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-add-cmim-pretrain) | Differs |
| `kermt-continue-pretrain` | [`plugins/nvidia-bionemo/skills/kermt-continue-pretrain`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-continue-pretrain) | Differs |
| `kermt-embed` | [`plugins/nvidia-bionemo/skills/kermt-embed`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-embed) | Differs |
| `kermt-finetune` | [`plugins/nvidia-bionemo/skills/kermt-finetune`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-finetune) | Differs |
| `kermt-infer` | [`plugins/nvidia-bionemo/skills/kermt-infer`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-infer) | Differs |
| `kermt-monitor` | [`plugins/nvidia-bionemo/skills/kermt-monitor`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-monitor) | Same |
| `kermt-pretrain-scratch` | [`plugins/nvidia-bionemo/skills/kermt-pretrain-scratch`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-pretrain-scratch) | Differs |
| `kermt-setup` | [`plugins/nvidia-bionemo/skills/kermt-setup`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/plugins/nvidia-bionemo/skills/kermt-setup) | Differs |
| `launch-nemo-rl` | [`skills/launch-nemo-rl`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/launch-nemo-rl) | Same |
| `nemo-fabric-build-adapter` | [`skills/nemo-fabric-build-adapter`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-fabric-build-adapter) | Differs |
| `nemo-mbridge-mlm-bridge-training` | [`skills/nemo-mbridge-mlm-bridge-training`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-mlm-bridge-training) | Same |
| `nemo-mbridge-multi-node-slurm` | [`skills/nemo-mbridge-multi-node-slurm`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-multi-node-slurm) | Same |
| `nemo-mbridge-perf-activation-recompute` | [`skills/nemo-mbridge-perf-activation-recompute`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-activation-recompute) | Same |
| `nemo-mbridge-perf-cuda-graphs` | [`skills/nemo-mbridge-perf-cuda-graphs`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-cuda-graphs) | Same |
| `nemo-mbridge-perf-expert-parallel-overlap` | [`skills/nemo-mbridge-perf-expert-parallel-overlap`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-expert-parallel-overlap) | Same |
| `nemo-mbridge-perf-hierarchical-context-parallel` | [`skills/nemo-mbridge-perf-hierarchical-context-parallel`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-hierarchical-context-parallel) | Same |
| `nemo-mbridge-perf-megatron-fsdp` | [`skills/nemo-mbridge-perf-megatron-fsdp`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-megatron-fsdp) | Differs |
| `nemo-mbridge-perf-memory-tuning` | [`skills/nemo-mbridge-perf-memory-tuning`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-memory-tuning) | Same |
| `nemo-mbridge-perf-moe-comm-overlap` | [`skills/nemo-mbridge-perf-moe-comm-overlap`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-moe-comm-overlap) | Same |
| `nemo-mbridge-perf-moe-hardware-configs` | [`skills/nemo-mbridge-perf-moe-hardware-configs`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-moe-hardware-configs) | Same |
| `nemo-mbridge-perf-moe-long-context` | [`skills/nemo-mbridge-perf-moe-long-context`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-moe-long-context) | Same |
| `nemo-mbridge-perf-moe-optimization-workflow` | [`skills/nemo-mbridge-perf-moe-optimization-workflow`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-moe-optimization-workflow) | Same |
| `nemo-mbridge-perf-moe-vlm-training` | [`skills/nemo-mbridge-perf-moe-vlm-training`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-moe-vlm-training) | Same |
| `nemo-mbridge-perf-parallelism-strategies` | [`skills/nemo-mbridge-perf-parallelism-strategies`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-parallelism-strategies) | Same |
| `nemo-mbridge-perf-sequence-packing` | [`skills/nemo-mbridge-perf-sequence-packing`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-sequence-packing) | Same |
| `nemo-mbridge-perf-tp-dp-comm-overlap` | [`skills/nemo-mbridge-perf-tp-dp-comm-overlap`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-perf-tp-dp-comm-overlap) | Same |
| `nemo-mbridge-recipe-recommender` | [`skills/nemo-mbridge-recipe-recommender`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-recipe-recommender) | Differs |
| `nemo-mbridge-resiliency` | [`skills/nemo-mbridge-resiliency`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-mbridge-resiliency) | Same |
| `nemo-retriever` | [`skills/nemo-retriever`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-retriever) | Same |
| `nemo-retriever-mcp` | [`skills/nemo-retriever-mcp`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-retriever-mcp) | Same |
| `nemo-rl-auto-research` | [`skills/nemo-rl-auto-research`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-rl-auto-research) | Differs |
| `nemo-rl-brev-etiquette` | [`skills/nemo-rl-brev-etiquette`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-rl-brev-etiquette) | Differs |
| `nemo-rl-docs` | [`skills/nemo-rl-docs`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-rl-docs) | Same |
| `nemo-rl-session-memory` | [`skills/nemo-rl-session-memory`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemo-rl-session-memory) | Same |
| `nemoclaw-user-guide` | [`skills/nemoclaw-user-guide`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/nemoclaw-user-guide) | Same |
| `tilegym-cutile-autotuning` | [`skills/tilegym-cutile-autotuning`](https://github.com/NVIDIA/skills/tree/6082b69f5fc93f713e7a5a59f6a54708e34bb82d/skills/tilegym-cutile-autotuning) | Same |

### Copied from Anthropic

**License:** Apache License 2.0 (see `LICENSE.txt` in each skill folder).
**Copyright:** Copyright 2026 Anthropic, PBC.

`claude-api` and `frontend-design` link to the older versions they were copied
from.

Source: [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) at commit `719bc4d770751e89b8937629f83a2f87bcdef070`.

| Skill | Original | Text |
|:---|:---|:---|
| `canvas-design` | [`skills/canvas-design`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/canvas-design) | Differs |
| `claude-api` | [`skills/claude-api`](https://github.com/anthropics/skills/tree/5128e1865d670f5d6c9cef000e6dfc4e951fb5b9/skills/claude-api) | Differs |
| `frontend-design` | [`skills/frontend-design`](https://github.com/anthropics/skills/tree/00756142ab04c82a447693cf373c4e0c554d1005/skills/frontend-design) | Differs |
| `internal-comms` | [`skills/internal-comms`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/internal-comms) | Differs |
| `mcp-builder` | [`skills/mcp-builder`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/mcp-builder) | Differs |
| `skill-creator` | [`skills/skill-creator`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator) | Differs |
| `slack-gif-creator` | [`skills/slack-gif-creator`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/slack-gif-creator) | Same |
| `theme-factory` | [`skills/theme-factory`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/theme-factory) | Same |
| `web-artifacts-builder` | [`skills/web-artifacts-builder`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/web-artifacts-builder) | Same |
| `webapp-testing` | [`skills/webapp-testing`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) | Differs |

### Adapted from Anthropic

HUMMBL rewrote these skills from Anthropic's originals. Little of the original
wording remains.
**License:** Apache License 2.0 (see `LICENSE.txt` in each skill folder).
**Copyright of the originals:** Copyright 2026 Anthropic, PBC.

| Skill | Original |
|:---|:---|
| `algorithmic-art` | [`skills/algorithmic-art`](https://github.com/anthropics/skills/tree/ef740771ac901e03fbca3ce4e1c453a96010f30a/skills/algorithmic-art) |
| `brand-guidelines` | [`skills/brand-guidelines`](https://github.com/anthropics/skills/tree/ef740771ac901e03fbca3ce4e1c453a96010f30a/skills/brand-guidelines) |

### Copied from Amazon Web Services

**License:** Apache License 2.0.
**Copyright:** Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.

Source: [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws/tree/554ab0a7d67c5f12181c09873c1cf19afa3b270a) at commit `554ab0a7d67c5f12181c09873c1cf19afa3b270a`.

| Skill | Original | Text |
|:---|:---|:---|
| `amazon-bedrock` | [`plugins/aws-core/skills/amazon-bedrock`](https://github.com/aws/agent-toolkit-for-aws/tree/554ab0a7d67c5f12181c09873c1cf19afa3b270a/plugins/aws-core/skills/amazon-bedrock) | Differs |
| `launch-with-aws` | [`plugins/aws-core/skills/launch-with-aws`](https://github.com/aws/agent-toolkit-for-aws/tree/554ab0a7d67c5f12181c09873c1cf19afa3b270a/plugins/aws-core/skills/launch-with-aws) | Differs |
| `signing-in-to-aws` | [`plugins/aws-core/skills/signing-in-to-aws`](https://github.com/aws/agent-toolkit-for-aws/tree/554ab0a7d67c5f12181c09873c1cf19afa3b270a/plugins/aws-core/skills/signing-in-to-aws) | Differs |

### Copied from Cloudflare

**License:** Apache License 2.0.

Source: [cloudflare/skills](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad) at commit `632f781b4a1f889050af7dbf70e83375135ba1ad`.

| Skill | Original | Text |
|:---|:---|:---|
| `agents-sdk` | [`skills/agents-sdk`](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/agents-sdk) | Differs |
| `durable-objects` | [`skills/durable-objects`](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/durable-objects) | Differs |
| `web-perf` | [`skills/web-perf`](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/web-perf) | Differs |

### Copied from Google DeepMind

**License:** Apache License 2.0 for software, and
[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) for everything else.
**Copyright:** Copyright 2026 Google LLC.

Many of these skills use outside databases that have their own terms. Google lists
them in [SKILL_LICENSES.md](https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/SKILL_LICENSES.md).

Source: [google-deepmind/science-skills](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce) at commit `370f8f33e5bb27dffe8289ea9bdec436686613ce`.

| Skill | Original | Text |
|:---|:---|:---|
| `alphafold-database-fetch-and-analyze` | [`skills/alphafold_database_fetch_and_analyze`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/alphafold_database_fetch_and_analyze) | Same |
| `alphagenome-single-variant-analysis` | [`skills/alphagenome_single_variant_analysis`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/alphagenome_single_variant_analysis) | Differs |
| `chembl-database` | [`skills/chembl_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/chembl_database) | Same |
| `clinical-trials-database` | [`skills/clinical_trials_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/clinical_trials_database) | Same |
| `clinvar-database` | [`skills/clinvar_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/clinvar_database) | Same |
| `dbsnp-database` | [`skills/dbsnp_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/dbsnp_database) | Same |
| `embl-ebi-ols` | [`skills/embl_ebi_ols`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/embl_ebi_ols) | Same |
| `encode-ccres-database` | [`skills/encode_ccres_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/encode_ccres_database) | Same |
| `ensembl-database` | [`skills/ensembl_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/ensembl_database) | Same |
| `foldseek-structural-search` | [`skills/foldseek_structural_search`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/foldseek_structural_search) | Differs |
| `gnomad-database` | [`skills/gnomad_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/gnomad_database) | Same |
| `gtex-database` | [`skills/gtex_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/gtex_database) | Differs |
| `human-protein-atlas-database` | [`skills/human_protein_atlas_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/human_protein_atlas_database) | Same |
| `interpro-database` | [`skills/interpro_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/interpro_database) | Same |
| `jaspar-database` | [`skills/jaspar_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/jaspar_database) | Same |
| `literature-search-arxiv` | [`skills/literature_search_arxiv`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/literature_search_arxiv) | Same |
| `literature-search-biorxiv` | [`skills/literature_search_biorxiv`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/literature_search_biorxiv) | Same |
| `literature-search-europepmc` | [`skills/literature_search_europepmc`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/literature_search_europepmc) | Same |
| `ncbi-sequence-fetch` | [`skills/ncbi_sequence_fetch`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/ncbi_sequence_fetch) | Differs |
| `openfda-database` | [`skills/openfda_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/openfda_database) | Differs |
| `opentargets-database` | [`skills/opentargets_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/opentargets_database) | Differs |
| `pdb-database` | [`skills/pdb_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/pdb_database) | Differs |
| `predictingthepast` | [`skills/predictingthepast`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/predictingthepast) | Same |
| `protein-sequence-msa` | [`skills/protein_sequence_msa`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/protein_sequence_msa) | Differs |
| `protein-sequence-similarity-search` | [`skills/protein_sequence_similarity_search`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/protein_sequence_similarity_search) | Differs |
| `pubchem-database` | [`skills/pubchem_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/pubchem_database) | Same |
| `pubmed-database` | [`skills/pubmed_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/pubmed_database) | Differs |
| `pymol` | [`skills/pymol`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/pymol) | Differs |
| `quickgo-database` | [`skills/quickgo_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/quickgo_database) | Same |
| `reactome-database` | [`skills/reactome_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/reactome_database) | Same |
| `string-database` | [`skills/string_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/string_database) | Same |
| `ucsc-conservation-and-tfbs` | [`skills/ucsc_conservation_and_tfbs`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/ucsc_conservation_and_tfbs) | Same |
| `unibind-database` | [`skills/unibind_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/unibind_database) | Same |
| `uniprot-database` | [`skills/uniprot_database`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/uniprot_database) | Differs |
| `uv` | [`skills/uv`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/uv) | Same |
| `workflow-skill-creator` | [`skills/workflow_skill_creator`](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/workflow_skill_creator) | Differs |

### Copied from GitHub Awesome Copilot

**License:** MIT License (see `LICENSE.txt` in the skill folder).
**Copyright:** Copyright GitHub, Inc.

Source: [github/awesome-copilot](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74) at commit `72b50b3a8e3730d0d4f715cb8202740894414f74`.

| Skill | Original | Text |
|:---|:---|:---|
| `postgresql-optimization` | [`skills/postgresql-optimization`](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/postgresql-optimization) | Differs |

## HUMMBL

Skills that list HUMMBL as their author are HUMMBL's own work.
`caveman-ponytail` builds on ideas from
[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) and
[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail).
**License:** Apache License 2.0 (see [LICENSE](LICENSE)), unless the skill's own `license` field says otherwise.
**Copyright:** © 2026 Reuben Bowlby. All rights reserved.

## Skills with no author listed

The catalog shows "Not listed" when a skill doesn't name its author. Nobody has
confirmed yet who wrote those skills, so don't assume they are HUMMBL's.

## Base120 0.2.0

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
