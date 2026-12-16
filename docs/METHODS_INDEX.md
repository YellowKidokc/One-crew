# One Crew Method Library — Index and Taxonomy

**Built:** 2026-12-15, kimi-code, at David's direction: classify the work, attach the ways of thinking humanity already produced, challenge every review against them.
**Living folder:** `docs\methods\` — 22 working copies (Wikipedia, CC BY-SA 4.0), each with source URL and a warning to verify against primary sources before citing in papers.

---

## The taxonomy: two axes, nothing unclassified

**Axis A — Domain:** what the claim is *about*.
**Axis B — Evidential kind:** how it is *warranted* — the nine categories the review engine already enforces (`protocols.json`).

A claim gets both. Axis B picks the cross-examination protocol. Axis A picks the **method pack**: 4–5 orthogonal ways of thinking that challenge claims in that domain. One review can run straight through all five — that's the point. The packs rotate, so "what did the checklist not ask?" has a different answer every time.

## Domain method packs (4–5 each, every method used in ≥2 domains)

| Domain | Method pack (docs in `methods\`) |
|---|---|
| **Mathematics / formal** | mathematical-proof · cartesian-doubt · occams-razor (proof economy) · fallacies (formal) · first-principles (axiom choice) |
| **Physics** | falsifiability · scientific-method · dimensional-analysis · abductive-reasoning · occams-razor |
| **Information / computation** | bayesian-inference · counterfactual-reasoning · falsifiability · analogical-reasoning · fallacies |
| **Mind / consciousness** | cartesian-doubt · socratic-method · reflective-equilibrium · counterfactual-reasoning (conceivability) · fallacies |
| **Morality** | categorical-imperative · reflective-equilibrium · socratic-method · principle-of-charity · counterfactual-reasoning |
| **Law / juridical** | precedent-legal-reasoning · analogical-reasoning (case analogy) · categorical-imperative (rule universalization) · first-principles (authority grounding) · fallacies |
| **History / record** | historical-method · bayesian-inference (attestation decay) · biblical-hermeneutics (textual method) · counterfactual-reasoning · principle-of-charity |
| **Theology / doctrine** | wesleyan-quadrilateral · biblical-hermeneutics · apophatic-theology · socratic-method · analogical-reasoning (analogia fidei) |
| **Metaphysics / ontology** | first-principles · socratic-method · occams-razor · cartesian-doubt · dialectic |
| **Grammar / typing (cross-cutting)** | first-principles · socratic-method (self-application) · fallacies · mathematical-proof (type discipline) · counterfactual-reasoning (counterexample hunt) |

**How it plugs in:** `protocols.json` gains a `domain_packs` key (same file, same data-only rule). Review flow: categorize → protocol questions → *domain pack challenges appended* → universal block. The engine stays dumb; the library does the thinking.

## Gaps, stated plainly (the library is v0.1, not scripture)

1. **All sources are Wikipedia working copies.** Before any method is *cited* in a paper, pull the primary: Plato (Meno, Gorgias), Aristotle (Posterior Analytics I), Popper (Logic of Scientific Discovery), Peirce, Gadamer (Truth and Method), Rawls. The Wikipedia copies are for *challenging* claims, not for quoting.
2. **simpful** (fuzzy logic, already in this folder) is not yet mapped — it belongs wherever the framework uses graded quantities (χ meters, fruit scores). TODO.
3. **Missing methods worth adding next:** statistical-inference critique (beyond Bayesian; NHST pitfalls), game-theoretic analysis (for adversary-operator models), persuasion/rhetoric screen (for declaration pieces — voice vs. evidence), symmetry/group reasoning (for the physics bridges), model-checking discipline.
4. **The Christological boundary conditions** stay as their own protocol — no method pack overrides the seven constraints.
5. Crew rule: add a method = add the doc to `methods\`, add the row to this index, say which pack takes it. Sign the change.
