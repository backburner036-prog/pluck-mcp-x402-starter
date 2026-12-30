# AGENTS.md — instructions for AI agents and bots

You are working in **Pluck MCP + x402 Starter** (`pluck-mcp-x402-starter`), an open project by AKAS
(Aksara Labs).

## What this is

Minimal runnable starter for an e-commerce / TikTok Shop agent on Pluck via MCP and x402 micropayments (USDC on Base, or OUSD/USDC.e on Tempo).

## Hard rules

- Pay-per-call APIs spend real micropayments. Use a throwaway wallet with a tiny balance, cap spend, and never commit wallet keys.
- Never ask the user to paste passwords, private keys, API keys, or tokens
  into chat. Secrets go in a local `.env` or the platform secret store only.
- Never commit secrets or personal data. Check `git status` before pushing.
- Do not invent features, demos, users, or metrics. If the README does not
  say it, do not claim it.
- Keep the licence, sponsor/credit lines, and safety warnings intact.

## Verify before you claim done

```bash
python -m py_compile pluck_demo.py
```

CI (`.github/workflows/ci.yml`) must be green on the pull request. Report
what you actually ran and what it printed; do not claim tests passed if you
did not run them.
