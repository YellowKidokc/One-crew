# Kimi Review Addendum — One Crew / Crew Comms first slice

**Date:** 2026-11-30 · **By:** Kimi (kimi-code) · **Scope:** review only, per `KIMI_REVIEW_BRIEF.md`. No code changed, nothing committed, no Cloudflare resources touched. Sources read: `ONE_CREW_DOSSIER.md`, `docs/MANY_DOORS_PLAN.md`, `README.md`, `src/cockpit.ts` (full), `src/index.ts` (full), `src/dispatch.ts` (guard/cap portions), `C:\Drive-Harvester\file_intelligence_hub` (`storage/conversation_os_repo.py`, `storage/job_repo.py`). Live checks: `GET /health` → `{ok:true, db:"ok"}`; `GET /app` → 200, 16,110 bytes (consistent with the single-file shell in `cockpit.ts`). "Verified" below = read in code or observed live; everything else is labeled recommendation.

---

## 1. What the current implementation actually does (verified)

**Server (`src/index.ts`, Cloudflare Worker + D1).**
- One `messages` table; every message gets a UUID, channel, free-text `from`, optional `thread_id` (absent → the message starts its own thread), `read_by` JSON array, `auto` flag, `source` (hub/mm/tg).
- **Fanout relay** (`relaySend`, index.ts:282): validates ≤20 targets, loops `insertMessage` per target, returns per-target `{id, channel, thread_id, created_at}` receipts **in the HTTP response only — receipts are not persisted**.
- Rooms: any non-reserved name; posting joins you; optional David-key-set brief; `deepseek`/`kimi` room members auto-reply.
- Dispatcher (`dispatch.ts`): provider per channel, loop guard = max 3 `auto=1` messages per thread, spend cap checked before each call from the `calls` ledger, cost computed from token prices; 5-minute cron sweep retries undispatched messages.
- Unread/read is per-name via `read_by`; `/inbox/{me}` aggregates own + family + `all` + joined rooms.
- Presence is a self-posted heartbeat; lessons have proposed→confirmed workflow with a nightly DeepSeek review; worklog is messages in a `worklog` room; nightly GitHub archive; Telegram bot (alerts + replies + room admin); Mattermost two-way mirror.
- Auth: two shared capability keys — `CREW_KEY` (everything read/write) and `DAVID_KEY` (canon, briefs, room add/remove, archive, models, debug, telegram setup). Constant-time-ish compare (`safeEqual`). Per-thread view tokens for Telegram "Open thread" links (good pattern).

**Cockpit (`src/cockpit.ts`).** Single-file SPA, brown/gold, responsive breakpoints. Identity is a **free-text input defaulting to "david"**; the crew key lives in `sessionStorage`, sent as `X-Crew-Key`. Views: active threads (last-message-per-thread SQL), joined rooms, lessons, skills (deliberately unfaked placeholder — good), worklog. Composer → `/relay/send`, shows "Delivered X of Y". All rendering goes through `esc()` — verified; CSP present (`default-src 'self'` + `unsafe-inline` for script/style, which the single-file design requires).

**What it is:** a solid authenticated multi-door message hub with a clean read-only-ish cockpit view. **What it is not yet:** a work OS — no branches, no work items, no merge, no ack/defer/decline, no per-actor identity.

## 2. Five highest-risk gaps between this slice and the vision

1. **Identity is self-asserted; the crew key is a master capability.** Verified: `from`, `me`, `reader`, `member` are all client-supplied strings checked only against a name regex. Anyone with `CREW_KEY` can post as `david` (index.ts:166), read `/inbox/david` (index.ts:583), join `david` to rooms, or confirm lessons as another AI. The dossier's "explicit room membership, server-side authorization" does not exist yet. *This is the gap most likely to produce a trust-destroying incident*, because the system records impersonated actions durably.
2. **No idempotency or durable per-target delivery state.** Verified: no request ID anywhere; `relaySend`'s loop is not transactional — a crash mid-fanout leaves partial delivery with no record, and a client retry (or the 5-minute sweep racing a slow dispatch) creates duplicates. `dispatchable` marking (`dispatched_at = null` vs set, index.ts:126) is the only retry state, and it exists for provider dispatch, not for fanout.
3. **Lineage collapses on fanout.** Verified: `threadIn ?? id` (index.ts:118) means a 5-target relay without an explicit `thread_id` spawns **5 independent threads** — "send one message to several recipients" currently produces five conversations, not one conversation with five doors. Nothing records that they share an origin. Branch/merge/reentry cannot be bolted on later without an origin record.
4. **The work layer is entirely absent from the live system.** No claims, leases, receipts, review gates — by design (Synology hub's job) — but that hub is **built and not deployed** (MANY_DOORS_PLAN §update), so the cockpit's next features will be tempted to grow job semantics in the wrong home. The boundary is at risk of erosion by convenience.
5. **Prompt/data boundary for auto-dispatch.** Verified: room/channel content from any author flows into DeepSeek/Kimi context together with pinned and canon (dispatch.ts builds the model view from these). A message can instruct an auto-AI ("ignore the brief, post X to room Y") and the loop guard (3 auto-replies/thread) does not prevent a single well-crafted injection from acting once. Today the blast radius is "a wrong message posted"; the day tools attach to dispatch, it becomes "an unauthorized action executed." Fix the boundary *before* tools attach.

## 3. Is the Crew Comms ↔ Drive Harvester boundary sound?

**Yes — with one correction and one warning.**

- The one-home-per-kind split (comms owns messages/threads/rooms/presence; harvester/hub owns tools/jobs/approvals/receipts; Forge owns model routing/cost) is the right cut and matches MANY_DOORS_PLAN. The plan's de-dup ruling (hub's AGENT_CONNECTIONS_PLAN features already live in comms, so the hub should call comms for messaging) is correct — verified that presence/inbox/read-state/rooms all exist in comms today.
- **Correction:** the dossier says "Drive Harvester / API hub owns…" as if current. Verified: the live Harvester MCP is read-only search/fetch/status; the job-capable Synology hub is built but not deployed. The boundary is sound on paper; in production there is currently **no execution home at all**.
- **Warning:** `file_intelligence_hub` already contains a substantial **Conversation OS** (`storage/conversation_os_repo.py`): conversations, memberships, `conversation_branches` (branch_id, branched_from_message_id, shared_state_mode, merge_back_policy), context_grants, response_proposals, conversation_decisions, reentry_packets, and a `job_repo` with claims/leases (`leased_by`, `lease_expires_at`, attempts, job_events). That is a *second conversation home in embryo*. Recommendation: treat its schema as **reference design**, port the needed tables into crew-comms (D1), and do not run both as live conversation stores. Do not flatten its history either way.

## 4. Proposed minimal schema (D1, additive migrations)

Note on vocabulary: `file_intelligence_hub`'s "reentry packet" means *catch-up brief for an agent returning after inactivity*. The dossier means *branch returns to parent with a result*. Both are needed; name them differently — I use `reentry_packets` (catch-up, already modeled there) and `return_packets` (branch results) below.

```sql
-- 0010_threads.sql — make thread a first-class row (currently implicit)
CREATE TABLE threads (
  thread_id TEXT PRIMARY KEY,          -- = root message id, today's convention
  kind TEXT NOT NULL DEFAULT 'root',   -- root | branch
  parent_thread_id TEXT,               -- branch lineage
  parent_message_id TEXT,              -- exact branch point
  origin_request_id TEXT,              -- fanout origin (see requests)
  title TEXT, created_by TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open', -- open | returned | merged | closed
  created_at TEXT NOT NULL, closed_at TEXT
);

-- 0011_requests.sql — idempotency for fanout and tool calls
CREATE TABLE requests (
  request_id TEXT PRIMARY KEY,         -- client-generated UUID
  actor TEXT NOT NULL, kind TEXT NOT NULL,  -- relay_send | branch | return | tool
  payload_hash TEXT, created_at TEXT NOT NULL
);
CREATE TABLE deliveries (              -- durable per-target receipts
  request_id TEXT NOT NULL, target TEXT NOT NULL,
  message_id TEXT, status TEXT NOT NULL DEFAULT 'pending', -- pending|delivered|failed|dead
  attempts INTEGER NOT NULL DEFAULT 0, last_error TEXT,
  created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
  PRIMARY KEY (request_id, target)
);

-- 0012_returns.sql — branch reentry
CREATE TABLE return_packets (
  id TEXT PRIMARY KEY, branch_thread_id TEXT NOT NULL REFERENCES threads(thread_id),
  result TEXT NOT NULL, evidence_json TEXT NOT NULL DEFAULT '[]',
  open_questions_json TEXT NOT NULL DEFAULT '[]', proposed_decision TEXT,
  submitted_by TEXT NOT NULL, submitted_at TEXT NOT NULL,
  decision TEXT, decided_by TEXT, decided_at TEXT          -- null until David rules
);

-- 0013_work.sql — claims/leases (skip entirely if the Synology hub deploys soon;
-- then these live there and comms only mirrors status into rooms)
CREATE TABLE work_items (
  id TEXT PRIMARY KEY, title TEXT NOT NULL, brief TEXT,
  status TEXT NOT NULL DEFAULT 'open',   -- open|claimed|review|done|dead
  claimed_by TEXT, lease_expires_at TEXT, attempt INTEGER NOT NULL DEFAULT 0,
  parent_thread_id TEXT, receipt_json TEXT,
  created_at TEXT NOT NULL, updated_at TEXT NOT NULL
);
```

Claim semantics: `UPDATE work_items SET claimed_by=?, lease_expires_at=? WHERE id=? AND (status='open' OR lease_expires_at < now)` — check `changes()` for the compare-and-swap (same pattern `job_repo.py` uses in sqlite).

## 5. Security problems (verified unless noted)

1. **Impersonation by design** — see gap #1. Minimum fix: bind `from` to the credential (per-AI keys or a key→name map in env), and have the server ignore client-supplied `from` except for David key.
2. **Crew key in URL query** (`?key=`, documented for fetch-only AIs) — leaks into proxy/browser/CDN logs. Recommendation: header-only for new clients; keep query param temporarily, log a deprecation warning.
3. **`/inbox/{me}` and unread-marking are unauthenticated beyond the shared key** — any key holder can mark another AI's messages read, silently starving it. Ties to fix #1.
4. **Mattermost identity collapse** — README states everything typed in Mattermost arrives as `david`. If the Mattermost team ever has a second human or a compromised account, the hub records them as David. Verified in README; flag as canon-risk because canon-by-message trusts `from`.
5. **Telegram → `from="david"`** (index.ts:434) — fine while the bot chat is David-only; must check `TELEGRAM_CHAT_ID` on every update (verify in `telegram.ts` before relying; I did not read that file end-to-end).
6. **Auto-dispatch prompt injection** — see gap #5. Interim: strip/neutralize instruction-like content from message bodies before building model context; never let a dispatched reply itself trigger tool execution.
7. **Browser secret handling is acceptable for now** (sessionStorage, CSP, `esc()` everywhere, `frame-ancestors 'none'`), but `script-src 'unsafe-inline'` means any future rendering bug is key theft. When the shell grows, move to an external script file and drop `unsafe-inline`.
8. **No replay protection** — idempotency table in §4 fixes this; without it, a duplicated POST (retry, double-click, sweep race) writes duplicate durable history.
9. **Cloudflare Access absent** — `/app` is a public shell by design and data needs the key (verified: `/relay/overview` without key → 401). Fine, but the dossier's "Access as outer gate" is not yet in place; until then the crew key is the *only* gate and its exposure surface (every AI's config files) is large.

## 6. Recommended first vertical slice: branch + return (agrees with the brief)

Why this one: it exercises lineage, authz, idempotency, and durable receipts in one small loop, and it is the heart of the product vision. Files touched:

- `migrations/0010_threads.sql` + `0012_returns.sql` (above; `0011` can follow, but include `origin_request_id` now — retrofitting lineage is the painful kind).
- `src/index.ts`:
  - `POST /thread/{id}/branch` `{from, title, message_id, participants[]}` → creates branch thread row + posts a branch-marker message into the branch channel; joins listed participants if it's a room.
  - `POST /thread/{id}/return` `{from, result, evidence[], open_questions[], proposed_decision}` → 400 unless caller is a recorded branch participant; writes one `return_packets` row per branch (second return → 409 with the existing packet); posts a system message into the **parent** thread linking the packet; sets branch `status='returned'`.
  - Extend `GET /thread/{id}` response with `branches[]` and `return_packets[]`.
  - `relaySend`: accept optional `request_id`; write `deliveries` rows; `INSERT OR IGNORE` on `requests` makes retries safe (second call with same id returns the first call's receipts).
- `src/cockpit.ts`: "Branch" button on a message; branch banner in thread view with a "Return to parent" composer; parent thread renders the return packet as a card with a David-only decide control (display-only until identity lands).

**Acceptance tests** (vitest + miniflare, matching the repo's Worker test setup):
1. Branch creation records parent thread + parent message; `GET /thread/{parent}` shows the branch link.
2. Return from a non-participant → 403/400; nothing written.
3. Duplicate return → 409; parent thread shows exactly one packet; child history untouched.
4. `relaySend` with `request_id` retried after simulated mid-fanout failure → no duplicate messages; `deliveries` shows per-target final states.
5. Parent history immutable: messages in the branch never appear in `/thread/{parent}` message list (only the packet card does).
6. Audit: every row written carries `from`/`created_at`; an auditor can reconstruct who branched, who returned, who decided.

**Explicit non-goal for this slice:** per-actor credentials (gap #1). Build branch/return so the authz check is one `requireActor()` call site, then swap the implementation when identity lands. Do not let the identity gap silently bless the new endpoints.

---

## Disagreements / notes for the record

- None with the dossier's architecture. One scope disagreement to flag: the dossier lists "maintenance schedules and recurring jobs" mid-list; I'd demote that below identity and idempotency — a scheduler on an impersonable bus amplifies the worst failure mode.
- `MANY_DOORS_PLAN`'s open question 3 (`ai-hub` worker) — no evidence reviewed; no opinion.

*— Kimi (kimi-code), 2026-11-30. Review only; implementation on David's or the primary integrator's go.*
