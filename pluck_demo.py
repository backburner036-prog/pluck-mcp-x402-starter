#!/usr/bin/env python3
"""Pluck MCP + x402 Ecommerce / TikTok Shop Agent Template — live demo.

Runs three real calls against https://plucklive.com, no API key needed:

1. Free hook scorer preview   GET  /api/v1/score-hook?hook=...
2. Official MCP server         POST /api/mcp (JSON-RPC tools/list)
3. x402 paid-endpoint probe    GET  /api/x402/extract-url-markdown
   (no payment attached -> expect HTTP 402 + an x402 payment challenge)

Stdlib only (urllib). Saves the combined live output to
examples/live-output-YYYY-MM-DD.json and prints a short summary.

Usage:
    python3 pluck_demo.py [--hook "your hook text"] [--url https://...]
"""

import argparse
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://plucklive.com"
TIMEOUT = 25

DEFAULT_HOOK = "Stop scrolling — this $19 gadget replaces 5 kitchen tools."
DEFAULT_URL = "https://plucklive.com/agents"


def _req(method, url, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/json")
    req.add_header("User-Agent", "pluck-mcp-x402-starter/1.0 (+https://plucklive.com)")
    if data:
        req.add_header("Content-Type", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.status, dict(resp.headers), resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")
    except Exception as e:  # network down, DNS, timeout...
        return 0, {}, f"{type(e).__name__}: {e}"


def _as_json(text):
    try:
        return json.loads(text)
    except Exception:
        return {"_raw": text[:2000]}


def score_hook(hook):
    """Free preview mirror: GET /api/v1/score-hook?hook=... (5 calls/day)."""
    url = BASE + "/api/v1/score-hook?" + urllib.parse.urlencode({"hook": hook})
    status, headers, body = _req("GET", url)
    return {"endpoint": url, "http_status": status, "response": _as_json(body)}


def mcp_tools_list():
    """Official MCP server (Streamable HTTP, JSON-RPC, no auth): tools/list."""
    url = BASE + "/api/mcp"
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {},
    }
    status, headers, body = _req("POST", url, body=payload)
    parsed = _as_json(body)
    tools = []
    if isinstance(parsed, dict):
        result = parsed.get("result") or {}
        tools = [t.get("name") for t in result.get("tools", []) if isinstance(t, dict)]
    return {
        "endpoint": url,
        "http_status": status,
        "tool_count": len(tools),
        "tools": tools,
        "raw": parsed,
    }


def x402_probe(url_to_extract):
    """Paid endpoint without payment: expect HTTP 402 + x402 challenge.

    Pluck's /api/x402/* endpoints are pay-per-call (USDC on Base via x402 v2,
    or OUSD/USDC.e on Tempo via MPP), $0.002-$0.05/call. This probe sends no
    payment on purpose, so the server answers 402 with the payment terms.
    """
    url = BASE + "/api/x402/extract-url-markdown?" + urllib.parse.urlencode(
        {"url": url_to_extract}
    )
    status, headers, body = _req("GET", url)
    challenge = {
        k: v
        for k, v in headers.items()
        if k.lower().startswith("x-") or "402" in k.lower() or "payment" in k.lower()
    }
    return {
        "endpoint": url,
        "http_status": status,
        "payment_challenge_headers": challenge,
        "response": _as_json(body),
    }


def main():
    ap = argparse.ArgumentParser(description="Pluck live demo (no key needed)")
    ap.add_argument("--hook", default=DEFAULT_HOOK, help="TikTok hook text to score")
    ap.add_argument("--url", default=DEFAULT_URL, help="URL to probe via x402")
    args = ap.parse_args()

    today = datetime.date.today().isoformat()
    out = {
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source": BASE,
        "note": "Live output captured by pluck_demo.py — free preview + MCP tools/list + x402 402 probe (no payment sent).",
        "score_hook": score_hook(args.hook),
        "mcp_tools_list": mcp_tools_list(),
        "x402_probe": x402_probe(args.url),
    }

    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(here, "examples", f"live-output-{today}.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)

    print(f"hook score: HTTP {out['score_hook']['http_status']} -> {json.dumps(out['score_hook']['response'])[:300]}")
    print(f"mcp tools/list: HTTP {out['mcp_tools_list']['http_status']} -> {out['mcp_tools_list']['tool_count']} tools: {', '.join(out['mcp_tools_list']['tools'][:12])}")
    print(f"x402 probe: HTTP {out['x402_probe']['http_status']} -> {json.dumps(out['x402_probe']['response'])[:300]}")
    print(f"saved: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
