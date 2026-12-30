# Pluck MCP + x402 Starter — FAQ

## What is this?

Minimal runnable starter for an e-commerce / TikTok Shop agent on Pluck via MCP and x402 micropayments (USDC on Base, or OUSD/USDC.e on Tempo).

## Who made it?

AKAS (Aksara Labs). See the README for the full story and credits.

## How do I check it works?

Run the project check from the repository root:

```bash
python -m py_compile pluck_demo.py
```

CI runs the same path on every pull request.

## Is it safe to use with real money / real data?

Pay-per-call APIs spend real micropayments. Use a throwaway wallet with a tiny balance, cap spend, and never commit wallet keys.

## Can I copy or modify it?

Check the `LICENSE` file in this repository; it states the terms. Keep the
copyright and licence notices when you reuse the code.

## Where do I report a bug or ask for a feature?

Open a GitHub issue using the templates in `.github/ISSUE_TEMPLATE/`.
Never paste secrets or personal data into an issue.
