# Review Engine (v0.1) — the checkbox that argues back

**Built:** 2026-12-15, David's design, implemented by Kimi (kimi-code).
**Grounding:** Thinking Systems Atlas, `logic_atlas` 03.05 (first principles: "make premises explicit; independently motivate the stopping point") and 03.06 (Socratic method: "encode question and response logs, not an automatic truth verdict"). Question sets also encode the failure modes the crew has actually hit: smuggled premises, the uniform-input BSC assumption, the factor-of-2 potential, equality-at-zero justice, branch-tag-as-proof.

## How it works

1. The reviewer names the **category** of the claim (the checkbox).
2. The engine returns the components for that categorization — the question set that categorization owes.
3. The reviewer answers every question **on the record**.
4. A signed receipt lands in `reviews\`. It is evidence that the cross-examination happened. It is not a truth verdict and never will be.

## Categories

| category | method | use for |
|---|---|---|
| `theological_axiom` | boundary elenchus | confessed roots, one-axiom statements |
| `grammar_claim` | first-principles reduction | typing/distinction rules |
| `science_rail` | source audit | physics/information claims |
| `structural_analogy` | bridge discipline | labeled analogies |
| `bridge_claim` | full F01 translation audit | cross-domain mappings |
| `formal_result` | Lane 4 reproduction audit | Lean/Z3 receipts |
| `derivation_owed` | debt tracking | unproven load-bearing steps |
| `christological_identification` | boundary-condition test | models touching the person of Christ |
| `empirical_claim` / `historical_claim` | source audit variants | observation and record claims |

Every review ends with the **universal block**: verdict (held/broke/overstated/revise) · blast radius (INERT/LOCAL/STRUCTURAL) · **what did the checklist not ask** · the steelmanned case *for* the claim · signature.

## Use

```bat
1 RUN REVIEW.bat
```
or directly:
```
python review_engine.py --list
python review_engine.py "saved regime reaches strictly more good" --category bridge_claim --by kimi-code
python review_engine.py --claim-file claim.md --category formal_result --by codex --answers "stmt||BUILD-CLEAN||...||"
```

Adding a category = adding an entry to `protocols.json`. No code change. Challenge the question sets the same way you'd challenge any claim: edit the JSON, sign the changelog.

**Method library:** `..\docs\METHODS_INDEX.md` + `..\docs\methods\` — 22 thinking-method documents (Socratic method, first principles, falsifiability, Bayesian inference, historical method, hermeneutics, precedent, dimensional analysis, the Wesleyan quadrilateral, apophatic theology, and more), each mapped to the domains they challenge. A claim carries two axes: its category (protocol above) and its domain (the pack in `protocols.json → domain_packs`). The full challenge = category protocol + domain pack + universal block.

## Rules of the house

- The engine **asks**; it never **rules**. David rules.
- A skipped question is recorded as skipped. Skipped questions are themselves reviewable.
- Receipts are CANDIDATE_DRAFT. Append objections; never rewrite another reviewer's receipt.
