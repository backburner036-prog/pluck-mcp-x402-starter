# Pluck MCP + x402 Ecommerce / TikTok Shop Agent Template

A minimal, runnable starter for building an e-commerce / TikTok Shop agent on
[Pluck](https://plucklive.com) — 16 pay-per-call APIs (URL-to-Markdown, Shopify
extract, SEO/GEO audit, TikTok hook scorer, script generator, objection
replies, product audit, live drops, and more) exposed through an official MCP
server and x402 micropayments (USDC on Base via x402 v2, or OUSD/USDC.e on
Tempo via MPP). See the agent catalogue at
[plucklive.com/agents](https://plucklive.com/agents).

> Built as an open-source example for a Pluck Taskmarket bounty.

## Install the MCP server (copy-paste)

```bash
claude mcp add --transport http pluck https://plucklive.com/api/mcp
```

Or drop `.mcp.json` from this repo into your Claude Code / Cursor project —
no API key, no auth, Streamable HTTP JSON-RPC. Tools include
`extract_url_markdown`, `detect_store_tech_stack`, `classify_buyer_intent`,
`audit_seo_geo_meta`, `verify_email`, `inspect_domain_intel`,
`inspect_github_repo`, `extract_reddit_thread`, `extract_shopify_product`,
`check_tiktok_compliance`, `score_tiktok_hook`, `generate_tiktok_script`,
`generate_objection_replies`, `audit_product_url`, `ask_product_host`,
`list_live_drops`, and more.

## Run the live demo (no key, no payment)

```bash
python3 pluck_demo.py
# python3 pluck_demo.py --hook "Stop scrolling — this $19 gadget replaces 5 kitchen tools."
```

Stdlib only — no dependencies to install. The script makes three real calls
to [plucklive.com](https://plucklive.com) and saves the full JSON to
`examples/live-output-YYYY-MM-DD.json`:

1. **Free hook scorer preview** — `GET /api/v1/score-hook?hook=...`
   (free preview mirrors of `/api/v1/*`, 5 calls/day, no key).
2. **MCP `tools/list`** — `POST /api/mcp` (JSON-RPC, lists every tool).
3. **x402 probe** — `GET /api/x402/extract-url-markdown?url=...` with no
   payment attached. Paid endpoints cost $0.002–$0.05/call; without payment
   the server answers **HTTP 402** with an x402 payment challenge — that 402
   *is* the expected proof the endpoint is live. To actually pay, attach an
   x402 client (USDC on Base) and retry with the `X-PAYMENT` header.

## Live output (captured 2026-12-11)

<!-- LIVE-OUTPUT-START -->
_Pending — egress from this machine was down when the repo was first built;
run `python3 pluck_demo.py` and the real output lands in
`examples/live-output-2026-12-11.json`, then paste the 3 summary lines here._
<!-- LIVE-OUTPUT-END -->

Full JSON: [`examples/live-output-2026-12-11.json`](examples/live-output-2026-12-11.json)

## Repo layout

```
pluck_demo.py            # the demo: hook scorer + MCP tools/list + x402 402 probe
.mcp.json                # Claude Code / Cursor MCP config (pluck server)
examples/
  live-output-*.json     # real output captured live from plucklive.com
LICENSE                  # MIT
```

## License

MIT — see [LICENSE](LICENSE).
