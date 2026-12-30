#!/usr/bin/env python3
"""VPS Deal Verifier MCP server (stdio, no dependencies).

Tools:
- deal_checklist: the cart-level verification checklist for a VPS deal
- score_deal: score a deal from verified facts; unverified items cap the score
"""
import json
import sys

CHECKLIST = """Verify at cart level, in order:
1. Selectable location for THIS plan in the dropdown (a location list is not stock)
2. Tax-inclusive cart total for the chosen term
3. Renewal price stated in cart/FAQ/terms (forum claims are not evidence)
4. Payment methods on the actual checkout page (annual plans may differ from monthly)
5. Promo deadline with timezone + current stock
6. Network reputation: packet loss, evening congestion, IP blocking, downtime reports
7. Terms: refund window, proxy/VPN policy, price-change clause, merchant age
Report verified vs unverified separately. Never present unverified facts as confirmed."""


def score_deal(args):
    checks = {
        "location_selectable": 20,
        "cart_total_verified": 15,
        "renewal_verified": 15,
        "payment_verified": 15,
        "network_reputation_ok": 20,
        "refund_terms_ok": 5,
        "merchant_established": 10,
    }
    score = sum(points for key, points in checks.items() if args.get(key))
    missing = [key for key in checks if not args.get(key)]
    verdict = "recommend" if score >= 85 else "caution" if score >= 60 else "do_not_recommend"
    return {"score": score, "verdict": verdict, "unverified_or_failed": missing}


TOOLS = [
    {
        "name": "deal_checklist",
        "description": "Return the cart-level checklist for verifying a VPS deal before recommending it.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "score_deal",
        "description": "Score a VPS deal (0-100) from verified facts. Unverified items earn no points.",
        "inputSchema": {
            "type": "object",
            "properties": {
                key: {"type": "boolean"}
                for key in [
                    "location_selectable", "cart_total_verified", "renewal_verified",
                    "payment_verified", "network_reputation_ok", "refund_terms_ok",
                    "merchant_established",
                ]
            },
        },
    },
]


def handle(req):
    method = req.get("method")
    if method == "initialize":
        return {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                "serverInfo": {"name": "vps-deal-verifier", "version": "1.0.0"}}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method == "tools/call":
        name = req["params"]["name"]
        args = req["params"].get("arguments", {})
        text = CHECKLIST if name == "deal_checklist" else json.dumps(score_deal(args))
        return {"content": [{"type": "text", "text": text}]}
    return {}


for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    req = json.loads(line)
    if "id" not in req:
        continue
    print(json.dumps({"jsonrpc": "2.0", "id": req["id"], "result": handle(req)}), flush=True)
