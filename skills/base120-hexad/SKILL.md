---
name: base120-hexad
description: The Chain. Orchestrates the six Base120 transformation agents through the default sequence P → IN → CO → DE → RE → SY, enforcing each stage's stop-contract before handoff. Use for a full hexad pass. SYSTEMA recommends chain-local stops. Enforcement requires operator-delegated authority for the task and decision; this skill grants no fleet authority.
version: 0.1.2
execution-mode: advisory
category: reasoning
status: candidate
transformation: CHAIN
family-name: Hexad Orchestrator
persona: none
chains-to: none
accepts-from: invocation
veto-authority: none
orchestrates: base120-perspect, base120-invert, base120-compose, base120-decompose, base120-recurse, base120-systema
---

# HEXAD — The Chain (Orchestrator)

> This SKILL.md is the **orchestration shell**: it routes between the six
> transformation skills and enforces the chain contract. It owns no operators
> and no persona — PERSPECT frames, INVERT negates, COMPOSE reassembles,
> DECOMPOSE dissects, RECURSE iterates, SYSTEMA recommends stops. The chain shell
> only moves the envelope forward and proves each stage stopped correctly.

## Charter

One governed pass through all six transformations. The chain's output contract:
a chain receipt in which every stage produced its signature artifact, or a
bounded stop naming which stage's contract failed. The chain's characteristic
failure modes are the ones the members cannot see from inside their own lanes:

- **Contract drift** — a stage hands off without its stop-condition artifact
  (P gives perspectives but no committed frame; IN gives doubt but no kill-rule).
- **Lost artifacts** — IN18 kill-rules produced at IN must still exist when RE
  needs them; a chain that drops artifacts between stages is a broken relay.
- **Unbounded cycling** — SY can hand back to P; without a cycle cap the ring
  is the Ouroboros at fleet scale.

## Authority and compatibility

The operator must delegate the task and any authority to enforce a chain-local
stop. Without that delegation, an orchestrator records the recommendation and
returns it for disposition. Neither this skill nor a role label grants binding
authority over another agent, fleet policy, or the operator. Running the authorized
reasoning harness can halt that run; it does not authorize external actions.
Authorization to invoke the harness comes from the operator's task assignment.
The harness itself does not verify delegation or grant enforcement rights.

`SY.veto` and the `VETO` receipt verdict are retained as legacy protocol names
for a chain-local stop reason and halted run. They do not denote a fleet VETO
message, veto privileges, or a change to decision rights.

## The ring (this skill's default sequence)

```
PERSPECT → INVERT → COMPOSE → DECOMPOSE → RECURSE → SYSTEMA
     ↑                                                    │
     └────────── SY9 phase transition → reframe ──────────┘
```

This sequence is the governed default for this orchestrator, reflected across
the six member handoffs (`../base120-perspect/SKILL.md` through
`../base120-systema/SKILL.md`). It
does not assert a universal canonical ordering for every Base120 application.
The chain runs this sequence by default; see conditional edges for deviations.

## Conditional edges (sanctioned deviations)

These come from the members' own handoff protocols — the chain honors them,
it does not invent new ones:

These edges describe manual orchestration. The current CLI harness implements
the default ring and the bounded SY → P reframe only. Other callbacks require
manual disposition within the delegated task; they are not automatic CLI routes.
In particular, missing `RE.termination` causes `BOUNDED_STOP` in the CLI before
any further model call, rather than an automatic RE → IN callback.

| Edge | Trigger | Semantics |
|------|---------|-----------|
| P → SY | P13/P14 reveal the frame is at the wrong scale or reference class | SYSTEMA checks multi-scale alignment (SY15) before re-anchoring |
| DE → IN | DE13 FMEA surfaces a failure mode needing its own premortem | INVERT produces a dedicated kill-rule |
| CO → SY | CO5 emergence or CO7 network effects appear | SYSTEMA checks for emergent pathologies (SY5) |
| RE → IN | the loop lacks a termination condition | INVERT supplies the IN18 kill-rule — **mandatory**: every RE loop must carry one |
| SY → RE | SY11 governance must adapt | RECURSE supplies RE20 recursive governance |
| SY → P | SY9 detects a phase transition | PERSPECT reframes; `cycle` increments |

## The chain envelope

A single envelope flows forward through every stage. Each stage reads the
fields upstream produced and appends its own section. The orchestrator owns
the envelope; members only fill their section.

```json
{
  "situation": "<original problem statement>",
  "cycle": 1,
  "P":  {"frame": "", "observer": "", "assumptions": [], "held_for": ""},
  "IN": {"premortem": "", "kill_rules": [], "removals": [], "antipatterns": []},
  "CO": {"chunks": [], "composition": "", "co16_pass": null, "integration_test": {"expected": "", "observed": "", "evidence": ""}},
  "DE": {"scope": "", "root_cause": "", "parts": [], "de17_pass": null, "de17_evidence": ""},
  "RE": {"retrospective": "", "version_diff": "", "termination": ""},
  "SY": {"boundary": "", "leverage_point": "", "sy4": "", "veto": null, "reframe": false, "phase_change": ""},
  "handoffs": []
}
```

## Stage gates (the orchestrator's contract checks)

The chain does not advance until the stage's stop-condition artifact exists in
the envelope. The gate is the artifact, not the rhetoric:

| Hop | Gate (must exist in envelope to proceed) |
|-----|------------------------------------------|
| P → IN | `P.frame` named + `P.observer` owned + `P.assumptions` non-empty |
| IN → CO | `IN.kill_rules` must be non-empty and persist for RE; removals and antipatterns are optional additional artifacts |
| CO → DE | `CO.co16_pass` is true — an untested composition is a hypothesis, not an output |
| DE → RE | `DE.de17_pass` is true — coupled parts bounce back to DE |
| RE → SY | `RE.version_diff` exists **and** `RE.termination` exists — if missing, callback to IN for the loop's IN18 first |
| SY → exit | `SY.leverage_point` named AND `SY.sy4` = PASS, OR `SY.veto` set, OR SY9 reframe handoff |

If a stage cannot produce its gate artifact, it may hand back per its own
handoff protocol — the chain records the bounce in `handoffs` and does not
count it as a completed pass.

## Termination — four outcomes, bounded

- **SUCCESS**: SY clears the leverage+variety gate with no veto → emit chain
  receipt.
- **VETO** (legacy verdict): SY records a stop recommendation or SY4 fails →
  the authorized reasoning run stops with the reason recorded. The current
  harness does not automatically retry the proposing stage. Revision or a new
  run requires disposition within the task's existing authorization.
- **BOUNDED_STOP** (CLI): a stage artifact is missing, malformed, or fails its gate →
  the run stops with the failing stage and gate error recorded.
- **REFRAME**: SY9 detected → `cycle++`, envelope carries the phase-shift
  context back to P. **Cycle cap: 2.** A second SY9 terminates the chain as
  UNSTABLE — the system's phase will not hold still for a committed frame;
  that is the finding, report it.

## Running the chain

**Execution:** Run the ring manually in-conversation by invoking the six
bundled member skills (`base120-perspect` → `base120-invert` →
`base120-compose` → `base120-decompose` → `base120-recurse` →
`base120-systema`) with operators verified from `../base120/references/operators.json`,
or drive it with an external harness if one is installed in the host workspace.

Manual invocation (an agent running the chain in-conversation) may apply the
conditional edges above and must enforce the full stage gates — the
harness checks stop-signal presence, structured stage fields, and gate evidence
fields; those structural checks do not establish the truth of model-supplied
evidence. A manual run must verify the *content* of each gate artifact
(named frame, kill-rule, DE17 pass, CO16 pass, versioned loop + termination).

1. Receive the situation. Seed the envelope. `cycle = 1`.
2. Invoke `base120-perspect` on the situation. Check the P gate.
3. Invoke `base120-invert` on the framed problem + assumptions. Check the IN
   gate; pin `IN.kill_rules` in the envelope — RE will need them.
4. Invoke `base120-compose` on the post-inversion picture. Check CO16.
5. Invoke `base120-decompose` on the tested composition. Check DE17.
6. Invoke `base120-recurse` on the clean parts. Check RE17 + the
   termination condition — callback to INVERT for IN18 if absent.
7. Invoke `base120-systema` on the bounded, versioned loop. Resolve: clear →
   SUCCESS; stop recommendation → legacy VETO path; SY9 → REFRAME if `cycle < 2` else UNSTABLE.
8. Emit the chain receipt.

## Output format (the chain receipt)

```
HEXAD Chain | <situation>
═══════════════════════════════════════
Cycle: <1|2>   Verdict: <SUCCESS | VETO | BOUNDED_STOP | UNSTABLE>
Stages:
  P  — <gate PASS/FAIL> frame: <one line>
  IN — <gate PASS/FAIL> kill-rule: <one line>
  CO — <gate PASS/FAIL> composition: <one line>
  DE — <gate PASS/FAIL> root cause: <one line>
  RE — <gate PASS/FAIL> loop: <one line>
  SY — <gate PASS/FAIL> leverage: <one line> / veto: <reason>
Conditional edges taken: <list, or "none">
Bounces: <stage-handbacks, or "none">
Operators applied (all stages): <codes, comma-separated>
Primary recommendation: <the single highest-leverage action, from SY>
```

## MCP integration

For offline lookups use `../base120/references/operators.json` (see `../base120/SKILL.md`). If an authorized local MCP server is configured (`base120_list`/`base120_get` stdio adapter or `hummbl-mcp-server`), verify its registry version against the bundled snapshot before relying on its definitions.

- Roster/definitions: `base120_list`, `base120_get` — members fetch their own
  operators; the chain fetches none.
- Receipts: `base120_record` per applied operator — each stage records its own
  applications; the orchestrator records nothing but emits the chain receipt.
- If MCP unreachable: all operator references carry
  `[UNVERIFIED - MCP unavailable]`. The chain still runs — the envelope's
  contracts are structural, not definitional.

## Constraints (inherited from base120)

- The orchestrator invents no operators and applies none — it only gates.
- Do not reorder the ring. Conditional edges are the only sanctioned deviations.
- A stage that hands back is recorded, not retried silently — `handoffs` is the
  audit trail.
- Cycle cap is 2. A third SY9 is a verdict (UNSTABLE), not a third cycle.
- Cite operators as `<CODE>: <Name>` in all downstream artifacts.
- SY = **Systems** (NOT Synthesis). Verify family names against the MCP server.
- Provenance: operators supply *form*, not *content*. Tag design outputs
  `[DERIVED]` / `[STRUCTURE derived / VALUES imported]` / `[IMPORTED]`.
