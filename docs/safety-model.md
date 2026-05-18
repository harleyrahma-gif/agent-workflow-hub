# Safety Model

## Wallet safety

The project uses a strict wallet-safe rule:

- No seed phrases.
- No private keys.
- No plain-text wallet files.
- No signing on the VPS.
- Public wallet addresses are allowed.
- The user signs manually from their own wallet.

For full automation, a separate burner wallet should be used, not a main wallet.

## Credential safety

Secrets should live in local secret stores, environment variables, or encrypted key managers. They should not be committed to GitHub.

## Human approval boundaries

Human approval is required for:

- Wallet signing.
- Production deployments.
- Deleting data.
- Changing account security settings.
- Sending public social posts if the content is sensitive.

## Why this matters

Agent workflows are powerful, but the safest setup is not maximum autonomy. The safest setup is selective autonomy: let agents handle repetitive, observable, reversible work while humans keep control over irreversible decisions.
