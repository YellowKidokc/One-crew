# Kimi Review Brief

## Your role

Please act as an independent product and architecture reviewer before making broad changes. The first cockpit slice is live, but it is intentionally incomplete. We need a candid assessment of whether this foundation can grow into the One Crew vision without becoming a collection of disconnected chat pages and job runners.

## Read in this order

1. `ONE_CREW_DOSSIER.md` in this folder
2. `D:\GitHub\crew-comms\docs\MANY_DOORS_PLAN.md`
3. `D:\GitHub\crew-comms\README.md`
4. `D:\GitHub\crew-comms\src\cockpit.ts`
5. Relevant relay and dispatch portions of `D:\GitHub\crew-comms\src\index.ts`
6. The existing Conversation OS models in `C:\Drive-Harvester\file_intelligence_hub`

Inspect the live cockpit at <https://comms.dlowehomelab.com/app> if your environment permits it.

## First assignment: review, do not redesign from scratch

Return a concise dossier addendum covering:

1. What the current implementation actually does, based on code rather than the vision statement.
2. The five highest-risk gaps between the current slice and a reliable multi-agent conversation/work OS.
3. Whether the boundary between Crew Comms and Drive Harvester is sound.
4. A proposed minimal schema for branches, work claims/leases, per-target delivery receipts, and reentry/merge packets.
5. Security problems, especially browser secrets, authorization, identity, prompt/data boundaries, tool approvals, and replay/idempotency.
6. One small next implementation you recommend that would prove the architecture, including exact files you would change and acceptance tests.

## Ground rules

- Preserve the current repository as the source of truth.
- Do not create a separate replacement application.
- Do not commit, deploy, or change Cloudflare resources until David or the primary integrator approves the bounded task.
- Distinguish verified code behavior from recommendations.
- Preserve branch and source history; do not flatten different conversations into an unlabeled summary.
- Report serious disagreement plainly.
- Prefer a small vertical slice with tests over a large speculative rewrite.

## Suggested first vertical slice

The strongest candidate is **branch and reentry**:

- Create a child thread from a parent message.
- Record parent thread and parent message IDs.
- Invite selected participants.
- Let the branch return a structured result, evidence links, unresolved questions, and a proposed decision.
- Display that reentry packet in the parent without erasing the child history.
- Test authorization, duplicate submission, partial failure, and auditability.

If you believe another slice is more important, explain why using evidence from the current code.

