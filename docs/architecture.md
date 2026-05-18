# Architecture

## Components

### 1. User interface
The user interacts through Telegram, which allows quick mobile-first task requests, status checks, and approvals.

### 2. Hermes Agent runtime
Hermes provides the main agent loop, tool calls, cron jobs, persistent memory, skills, shell access, browser automation, and messaging delivery.

### 3. Skill layer
Markdown skills encode reusable procedures. A request is routed to the relevant skill before execution. This is useful for recurring tasks such as GitHub repo management, wallet safety, browser automation, or robotics task monitoring.

### 4. Cron layer
Scheduled jobs run independently and report back to the user. Example: monitor a robotics hub every two hours and notify when new tasks appear.

### 5. Human-in-the-loop safety layer
Risky actions are separated from safe automation. For example, testnet tasks can be automated up to the point where a wallet signature is needed; the human signs manually.

## Long-chain reasoning flow

1. Understand the user's goal.
2. Load the matching skill or workflow.
3. Inspect current system state.
4. Execute low-risk steps automatically.
5. Stop at irreversible or credential-sensitive steps.
6. Report evidence and next actions.
7. Save reusable knowledge as skills when appropriate.

## Multi-agent collaboration

For larger tasks, the system can split work into subagents:

- Research agent: gather endpoints, docs, or requirements.
- Builder agent: implement files/scripts.
- Reviewer agent: inspect safety and correctness.
- Operator agent: run commands, push to GitHub, or schedule cron jobs.

This reduces context overload and keeps tasks modular.
