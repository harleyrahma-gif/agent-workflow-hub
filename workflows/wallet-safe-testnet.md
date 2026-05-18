# Workflow: Wallet-Safe Testnet Automation

## Goal
Participate in testnet activities without exposing private keys to the agent or VPS.

## Flow

1. User provides project link and public wallet address.
2. Agent reads docs and identifies tasks.
3. Agent completes non-sensitive actions automatically:
   - forms
   - check-ins
   - faucet eligibility checks
   - API reads
   - status tracking
4. For on-chain actions, agent gives step-by-step instructions.
5. User signs manually in wallet.
6. Agent records progress and next steps.

## Safety rule
The agent must never store or operate private keys. Manual signing is the boundary.
