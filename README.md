# Agent Workflow Hub

A practical proof-of-work repository showing how I use AI agents and agent-driven workflows to run daily automation, infrastructure operations, crypto/testnet workflows, and human-in-the-loop safety checks.

This project was created as a public demonstration for agent tooling review. It focuses on **Hermes Agent + OpenClaw-style skills**: long-running cron agents, workflow routing, task monitoring, safe wallet workflows, GitHub-ready documentation, and multi-agent execution patterns.

## What problem does this solve?

Most automation setups are brittle: they run scripts, fail silently, and require a human to remember every dashboard, cron job, task queue, wallet risk, and operational rule. This project solves that by using an agent as an orchestration layer:

- Monitor recurring opportunities and task dashboards.
- Route user requests to the correct workflow/skill.
- Maintain context across sessions using memory and skills.
- Run safe autonomous actions where possible.
- Keep sensitive actions, especially wallet signing, human-approved.
- Produce proof logs that can be reviewed later.

## Core idea

The system is built around an **agent operating loop**:

```mermaid
flowchart TD
    A[User request / cron trigger] --> B[Intent router]
    B --> C{Workflow type}
    C -->|Task monitoring| D[Cron job + API/browser check]
    C -->|Code/project work| E[Subagent / git workflow]
    C -->|Testnet/Web3| F[Public-address automation + manual signing]
    C -->|Ops| G[VPS diagnostics + safe shell commands]
    D --> H[Summarize result]
    E --> H
    F --> H
    G --> H
    H --> I[Telegram/GitHub/README proof output]
    I --> J[Human review / next action]
```

## Agent tools used

- **Hermes Agent** for Telegram-based autonomous operations, cron jobs, memory, tools, and skill loading.
- **OpenClaw-style skill routing** via `SUPERAGENT` folder and markdown skills.
- **GitHub workflows** for project publishing and review artifacts.
- **Browser automation / API inspection** for dashboards and task portals.
- **Cron agents** for scheduled checks and notifications.

## Example workflows included

- `workflows/axis-task-monitor.md` — monitoring a robotics task hub and reporting new active tasks.
- `workflows/wallet-safe-testnet.md` — doing testnet automation without exposing private keys.
- `workflows/agent-skill-router.md` — routing tasks to specialized markdown skills.
- `workflows/github-proof-pipeline.md` — turning agent output into reviewable GitHub proof.

## Safety model

This repo intentionally separates automation into two buckets:

1. **Autonomous-safe**
   - API reads
   - public dashboards
   - logs
   - GitHub documentation
   - reminders
   - task monitoring

2. **Human-sign required**
   - wallet transactions
   - private key operations
   - irreversible account changes
   - sensitive credentials

The agent never needs a private key for the included workflows.

## Impact

This workflow makes an individual operator function like a small automation team:

- Recurring monitoring jobs run without manual checking.
- Agent memory prevents repeated setup work.
- Human review stays in the loop for risky operations.
- GitHub output gives reviewers a concrete artifact instead of just a text claim.
- The same workflow can be reused for new testnets, robotics tasks, API dashboards, or infrastructure checks.

## Repository structure

```text
.
├── README.md
├── docs/
│   ├── architecture.md
│   ├── usage-impact.md
│   └── safety-model.md
├── workflows/
│   ├── agent-skill-router.md
│   ├── axis-task-monitor.md
│   ├── github-proof-pipeline.md
│   └── wallet-safe-testnet.md
├── examples/
│   ├── cron-job-prompt.md
│   ├── form-answer.md
│   └── telegram-status-example.md
└── scripts/
    └── public_wallet_check.py
```

## Review note

This project is intentionally lightweight and transparent. The goal is to prove real agent usage patterns: long-chain task execution, cron-driven autonomy, memory/skill routing, and safe human-in-the-loop workflows.
