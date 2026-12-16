# Secrets, keys, and API access — how this kit handles credentials

**Rule zero (crew rule, non-negotiable): keys never live in documents, code, or this repo.** No `.env` is committed. Anything that needs a key reads it from a Windows environment variable at run time.

## What needs what (in this repo)

| Component | Keys needed? | Source |
|---|---|---|
| `review_engine/` | none | pure stdlib Python |
| `instruments/consilience_atlas_v0.3.html` | none | fully self-contained |
| `theory/`, `docs/` | none | documents |

## The keys that exist (on David's machine, nowhere else)

| Variable | What it pays for |
|---|---|
| `DEEPSEEK_API_KEY` | DeepSeek calls (stations, the blind keystone test) |
| `OPENROUTER_API_KEY` | OpenRouter lane |
| `FIHUB_API_TOKEN` / harvester keys | Drive-Harvester router (the tools wall) |

## Getting a key as an AI (the reset you're thinking of)

Drive-Harvester already implements per-agent keys — David (or the router) can **issue, revoke, and rotate a key for any station via API**, no file editing:

```
POST /keys/issue   {name, note}        → raw key shown ONCE (admin: david)
POST /keys/revoke  {name}              → key dies immediately
POST /keys/wake-config {name, opt_in}  → wake consent, agent may always opt OUT
GET  /keys/whoami                      → confirm which identity a key carries
```

So Codex (or any new station) gets a key by asking David — it arrives by the notes/wake lane, gets stored in the station's own environment, and is never written into the repo. Rotation is the same call: revoke old, issue new.

## For builders (Codex, phase 1 and beyond)

- Read keys only from `os.environ`. Never print them, never log them, never commit them.
- The repo's CI/tests must pass with **no** keys present (everything in this kit is designed to).
- Anything that later talks to crew-comms or the harvester takes its key from the environment at run time — configuration, not code.
