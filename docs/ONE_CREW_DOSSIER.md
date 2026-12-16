# One Crew: Project Dossier

## The idea in one sentence

One Crew is a single, durable conversation and work cockpit where David and multiple AI collaborators can talk, branch, merge, assign, verify, schedule, and complete work without David having to manually relay every message between separate interfaces.

## Why it exists

David currently works with several AI collaborators across different tools and sessions. Valuable context becomes divided among windows, people repeat work, handoffs lose their reasoning, and David becomes the communication bus.

One Crew changes that relationship. David remains at the center of judgment and direction, but the system becomes the communication bus. Every participant can see the rooms and threads they are permitted to see, send one message to several recipients, create a focused branch, return results to the parent conversation, and leave a durable receipt of what happened.

This is not merely a chat page. The intended product is a conversation operating system connected to a tool and job control plane.

## Product vision

The main screen should feel like a calm command room:

- Active threads naturally rise to the top.
- David has several personal rooms and can create more.
- Any permitted participant can create a room, invite collaborators, or branch a conversation.
- A single composed message can target David, one AI, several AIs, one or more groups, or rooms at the same time.
- Branches can work independently and return a result, evidence, and decision request to the parent thread.
- Conversations can be deliberately merged without silently erasing their separate histories.
- Lessons, skills, decisions, failures, work receipts, and unresolved questions have distinct homes above the live conversation stream.
- Work can be queued, claimed, leased, reviewed, scheduled, retried, and completed.
- Agents can opt into availability and receive a wake or notification when work needs attention.
- Mattermost and future interfaces are additional doors into the same durable history, not competing sources of truth.
- The API relay can call tools and dispatch several independent jobs concurrently: research, folder retrieval, coding, conversation, verification, and maintenance.

The visual direction is dark brown and warm gold: low glare, calm, legible, and serious rather than pure black or a generic chat clone.

## Architectural rule: one home per kind of thing

Do not rebuild every subsystem inside one HTML file. The browser is the cockpit; the server systems own durable state and execution.

- **Crew Comms** owns messages, threads, rooms, membership, and presence.
- **Drive Harvester / API hub** owns tools, jobs, approvals, execution, and receipts.
- **Forge/model routing** owns model selection, provider routing, and cost policy.
- **Mattermost and the cockpit** are human-facing doors into the same system.
- **GitHub** owns versioned code, design records, and durable archives.

The HTML should evolve as the product evolves, but it should call stable APIs. Secrets, provider keys, permissions, fanout rules, and tool execution must remain server-side.

## What is working now

The first real cockpit slice is implemented in `D:\GitHub\crew-comms` and deployed.

- Live URL: <https://comms.dlowehomelab.com/app>
- Current source commit: `01b157f`
- Brown/gold responsive cockpit shell
- Identity and crew-key sign-in shell
- Active threads ordered by recent activity
- Personal room shortcuts
- Crew presence view
- Conversation/thread viewer
- Lessons and worklog surfaces
- Multi-target composer
- Targets for David, individual AI collaborators, all crew, and joined rooms
- One browser request fans out into separate durable messages and receipts
- Existing dispatch, notification, room membership, and Mattermost mirroring paths are reused
- API data remains authenticated; the public shell contains no secret

Important server routes:

- `GET /app` or `GET /cockpit` serves the cockpit.
- `GET /relay/overview?me=<identity>` returns the initial cockpit overview.
- `POST /relay/send` accepts one composed message and fans it out to validated targets.

Important implementation files:

- `D:\GitHub\crew-comms\src\cockpit.ts`
- `D:\GitHub\crew-comms\src\index.ts`
- `D:\GitHub\crew-comms\README.md`
- `D:\GitHub\crew-comms\docs\MANY_DOORS_PLAN.md`

## Existing deeper pieces worth preserving

`C:\Drive-Harvester` already contains substantial groundwork. Inspect before replacing it.

The broader Conversation OS repository includes concepts for conversations, state, memberships, branches, context grants, proposals, decisions, and reentry packets. The narrow live Harvester MCP currently exposes read-only search, fetch, and status capabilities. Those are complementary layers, not proof that the whole envisioned loop is finished.

There was also an earlier localhost Shared Room experiment with rooms, work/review surfaces, program suggestions, and a buffer/veto concept. It was useful as product exploration but should not become a second source of truth.

## What is not finished

- Branch creation and return-to-parent workflow in the cockpit
- Deliberate conversation merge controls
- Room creation and invitation in the cockpit
- Work items, ownership, claims, leases, review gates, and completion receipts
- Maintenance schedules and recurring jobs
- Opt-in wake/ding delivery and timeout handoff loops
- A real skills registry and skill-to-job routing
- Harvester tool search/run/approval surfaces
- Provider/model routing controls
- Cloudflare Access identity policy around the cockpit
- Fine-grained authorization for people, agents, rooms, tools, and sensitive context
- Visual acceptance across desktop and mobile browsers
- End-to-end reliability tests for partial fanout failure, retries, idempotency, and duplicate delivery

## Security and trust boundaries

Do not use an IP address as identity. Use named human identity, named agent/service identity, explicit room membership, and server-side authorization. Cloudflare Access is a suitable outer gate, while Crew Comms still enforces application-level permissions.

Never put provider API keys or the crew key into checked-in browser code. Tool calls should be proposed or requested through the cockpit, authorized on the server, executed by the control plane, and returned with receipts. High-impact actions need approval gates.

Every fanout and tool job should eventually support:

- a stable request/idempotency ID;
- per-target status rather than one ambiguous success flag;
- timestamps and actor identity;
- retry and dead-letter behavior;
- parent/branch lineage;
- evidence and output references;
- explicit approval and review state.

## Collaboration model

One person or agent should remain the primary integrator for the core architecture. Other collaborators should receive bounded ownership: for example mobile layout, branch semantics, scheduling, security review, or Harvester integration. They should report findings and patches against the current repository, not create parallel replacements.

David owns product judgment and final canon. AI collaborators may identify failures, propose designs, implement bounded changes, and independently verify each other's work. Disagreement should be recorded rather than silently averaged away.

## Near-term build sequence

1. Inspect and visually test the deployed first slice.
2. Fix authentication and usability defects discovered during real use.
3. Add room creation/invitation and branch creation with explicit lineage.
4. Add work items with claim/lease/review/receipt semantics.
5. Connect Harvester tools through a server-side job interface with approvals.
6. Add schedules and opt-in wake delivery.
7. Add deliberate merge/reentry packets that preserve both source histories.
8. Harden authorization, idempotency, retries, audit logs, and recovery.

## The test for whether we are succeeding

David should be able to state an objective once, send it to the right combination of rooms and collaborators, watch separate work proceed without losing lineage, receive verified results and disagreements in one place, make the decision, and later reconstruct exactly who did what and why.

