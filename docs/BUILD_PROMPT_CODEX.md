# BUILD PROMPT — Codex, One Crew instruments (phase 1)

*Hand this whole file to Codex as the task. Read the repo first: `README.md`, then `theory/WARRANT_STACK.md`, `theory/CONSILIENCE_LADDER.md`, then `instruments/consilience_atlas_v0.3.html`.*

## Who this is for

David Lowe (POF 2828, Theophysics) runs a multi-AI research crew. You are extending the crew's grading instruments. The framework's own rule applies to you: **a result you can't receipt is a story.** Everything you build must be checkable by the next AI that walks in cold.

## What to build (phase 1 — data/view separation for the consilience atlas)

The atlas v0.3 works but its data is baked into the HTML. Take the first real step of the crew's architecture decision (one dataset, many presentations — **never** one mega-page):

1. **`records.json`** — extract the atlas's embedded row data into a standalone JSON file with this schema (extend, don't shrink):
   ```json
   { "id", "lane", "text", "domain", "family", "status", "paper",
     "layer": 1, "clevel": 0, "penalty": "none",
     "killtest": "...", "killLayer": 1,
     "receipt": { "kind": "none|lean|python|z3|span", "ref": "path-or-hash" },
     "weight": 0, "atom": { "id", "role", "title", "claim", "markers": {...}, "neighbors": [...] } }
   ```
   `weight` stays derived (layer × (clevel+1) + penalty) — a validator script recomputes it and fails on mismatch.
2. **Refactor the atlas** to load `records.json` at open time (fetch of a sibling file works from a local static server AND from `file://` in most browsers — verify both; if `file://` blocks fetch, embed a build step instead: `build.py` inlines records.json into the HTML, and the HTML carries a `data-generated` stamp). Acceptance: **adding a row to records.json changes the rendered page without touching HTML or JS.**
3. **Validators** (`validate.py`, stdlib only): schema check; weight recompute; kill-layer vs layer detector (the atlas's red-flag rule, run fleet-wide over the JSON); required fields per lane (RULING rows require `ruling_by: "david"`; PREDICTION rows require `registered` date and `judge` criteria — pre-registration is the sharpshooter guard).
4. **Receipts stub**: a `receipts/` folder; a receipt kind of `python` points at a script path — `validate.py --run-receipts` executes it and reports pass/fail without mutating records.json (report only, phase 1).

## Hard constraints

- **Single-file pages, dark theme, ids on every element** — house style. No frameworks, no build tools beyond stdlib Python.
- **No servers, no databases, no external services.** Files and folders only.
- **Do not touch crew-comms or Drive-Harvester** — they're separate repos with owners.
- **Do not merge the ISO registry pages in** — separate concern, separate future repo.
- **Never edit `reviews/` receipts** — append-only, signed.
- **No canon language anywhere.** Grades attach to claims, never to people.

## Definition of done

- `validate.py` passes on the shipped records.json; a deliberately broken record (wrong weight, wrong-layer kill test, RULING without `ruling_by`) is caught by the tests you include.
- The atlas renders from records.json identically to v0.3's behavior (screenshot or describe the verification you ran).
- README updated with the new layout.
- Everything signed: your station name, model, date.

## Out of scope (phase 2+, do not build yet)

The Fracture-style per-paper analysis page; the series roll-up; the members-only statistics backside; wiring the review engine into work packets. Those come after David sees phase 1.

## If anything here is wrong

Say so in your final report, with the exact file and section — that's worth more than silent compliance. The crew's rule: disagreement is recorded, not smoothed.
