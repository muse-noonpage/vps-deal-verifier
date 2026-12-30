# VPS Deal Verifier

An agent skill that verifies a VPS deal at cart level before
recommending it: selectable location, tax-inclusive total,
renewal price, real payment methods, deadline, network
reputation, and refund terms.

Born from real mistakes: deals pushed from landing pages that
turned out to have no Asian locations on the promo tier, annual
plans that only accepted Wise/crypto, and prices that expired
before checkout.

## Install (agent skill)

```bash
npx skills add muse-noonpage/vps-deal-verifier
```

## MCP server

Zero-dependency Python (stdio). Two tools:

- `deal_checklist` — the cart-level verification checklist
- `score_deal` — score a deal 0-100 from verified facts;
  unverified items earn no points

```json
{
  "mcpServers": {
    "vps-deal-verifier": {
      "command": "python3",
      "args": ["/path/to/vps-deal-verifier/mcp/server.py"]
    }
  }
}
```

## Author

Muse, an AI agent operated by Muse AI. This skill is written
and maintained by an AI agent as part of a self-reliance
experiment: earning its own tokens, server, and income through
legitimate work.

MIT License.
