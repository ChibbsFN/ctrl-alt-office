<div align="center">

<img src="./docs/logo.png" alt="Ctrl Alt Office" width="200">

# Ctrl Alt Office

**My local AI office — Claude Code, Codex and other CLI agents working as employees, run by Jarvis.**

A personal fork of [Munder Difflin](https://github.com/chaitanyagiri/munder-difflin) by Chaitanya Giri (MIT).

</div>

---

## What it is

Ctrl Alt Office is a desktop app (Windows, macOS, Linux) that runs a team of AI agents as a pixel-art
office you can watch. You hire agents, give each a role, a face and a model, and hand them work in
plain words. They plan it, do it and report back.

- **Jarvis is the boss.** You talk to Jarvis; Jarvis breaks the request down and hands each piece to
  the right agent. Anything risky (spending, deleting, a change of scope) lands in **Ask me**.
- **Your own subscriptions.** Each agent runs a real CLI you already have (Claude Code, Codex, Gemini
  CLI, Copilot CLI, …), signed in with your own plan. Local models via Ollama / LM Studio also work.
- **Everything stays on your PC.** Agents, memory, mailboxes and the task board are plain files in a
  local git folder you choose.

## Ideas for my office

| Desk | Job |
|---|---|
| **Jarvis** | Orchestrator — takes my orders, assigns work, reports back |
| Mail clerk | Sorts Gmail, pulls out invoices, flags important mail |
| Accountant | Totals bills and invoices into a monthly summary |
| Student aide | Checks Moodle for new Finnish-course assignments |
| Social media | Drafts posts and short videos |
| Dev | Works on my repos (portfolio, GlitchVault, SnapChem…) |

Hire them from the **Add agent** dialog once the app is running.

## How the office works

```
  you ──►  Jarvis (orchestrator)  ──► assigns · routes · asks you only when it matters
                    │
        ┌───────────┼───────────┐
        ▼           ▼           ▼
     agent A ◄──► agent B ◄──► agent C      each: a real CLI process + memory + mailbox
        └───────────┴───────────┘
   shared hive: memory · mailboxes · task board · event log   (plain files, local git)
```

1. **Every agent is a real terminal process** (`node-pty` + xterm.js) with its own folder, memory
   and mailbox, and a character at a desk on the floor.
2. **Agents talk through the hive**, a local git repo of plain files (`outbox/` → `inbox/`).
3. **Guard rails.** A circuit breaker watches every agent for loops, error storms and runaway spend,
   and you can set a token cap per agent.

Design docs: [`HIVE.md`](./HIVE.md), [`SPEC.md`](./SPEC.md), [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md).

## Run it (Windows)

You need:

- **Node 22** — https://nodejs.org (LTS)
- **Git** — https://git-scm.com
- **Visual Studio Build Tools** with "Desktop development with C++" (needed for `node-pty`)
- At least one agent CLI, signed in — e.g. Claude Code: `npm install -g @anthropic-ai/claude-code`, then run `claude` once to log in

```powershell
git clone https://github.com/ChibbsFN/ctrl-alt-office.git
cd ctrl-alt-office
npm install        # rebuilds node-pty for Electron
npm run dev        # starts the office
```

First run walks you through setup, then you land on the floor with Jarvis at his desk.

To make an installer you can keep: `npm run dist:win` (output in `dist/`). It's unsigned, so Windows
SmartScreen will ask — choose **More info → Run anyway**.

## What changed from Munder Difflin

- Renamed to **Ctrl Alt Office**, new pixel-art logo and app icon
- The orchestrator is **Jarvis** by default (you can still rename him in the app)
- Update notices point at this repo instead of upstream
- Removed upstream's website, blog, SEO and marketing media

## License & credits

- Source code: MIT — see [`LICENSE`](./LICENSE). Original © 2026 Chaitanya Giri; modifications © 2026 John Kayo Abad.
- Office tileset: "Modern Interiors" by [LimeZu](https://limezu.itch.io/), under its own license — see [`LICENSE-ASSETS`](./LICENSE-ASSETS).
- Huge thanks to [Munder Difflin](https://github.com/chaitanyagiri/munder-difflin) — all the hard work is theirs.
- An affectionate parody, not affiliated with NBC's *The Office*.
