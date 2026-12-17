<p align="center">
  <img src="https://img.shields.io/badge/VC-Intelligence-0d9488?style=for-the-badge&labelColor=111110&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjgiIGhlaWdodD0iMjgiIHZpZXdCb3g9IjAgMCAyOCAyOCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB4PSIyIiB5PSIyIiB3aWR0aD0iMTAiIGhlaWdodD0iMTAiIHJ4PSIyIiBmaWxsPSIjNGY5OGEzIi8+PHJlY3QgeD0iMTYiIHk9IjIiIHdpZHRoPSIxMCIgaGVpZ2h0PSIxMCIgcng9IjIiIGZpbGw9IiM0Zjk4YTMiIG9wYWNpdHk9IjAuNyIvPjxyZWN0IHg9IjIiIHk9IjE2IiB3aWR0aD0iMTAiIGhlaWdodD0iMTAiIHJ4PSIyIiBmaWxsPSIjNGY5OGEzIi8+PHJlY3QgeD0iMTYiIHk9IjE2IiB3aWR0aD0iMTAiIGhlaWdodD0iMTAiIHJ4PSIyIiBmaWxsPSIjNGY5OGEzIiBvcGFjaXR5PSIwLjQiLz48L3N2Zz4=" alt="VC Intelligence" />
</p>

<h1 align="center">VC Intelligence (Taylor)</h1>

<p align="center">
  <strong>AI-powered investor due diligence — 4 sequential adversarial phases from startup name to full intelligence packet.</strong>
</p>

---

## Quick Start (Zero API Keys — Run with Your Own Agent)

Clone this repo, open it in **Claude Code, Antigravity, Cursor, or Codex**, and type one sentence:

> *"Run Taylor on [Startup Name]"*

Your agent automatically reads [`CLAUDE.md`](CLAUDE.md) / [`SKILL.md`](SKILL.md), runs all **4 sequential research phases** using your existing subscription and built-in web search, bundles the outputs into a self-contained interactive report via [`scripts/build-packet.py`](scripts/build-packet.py), and opens it in your browser—no API credits, no Vercel deploy, and no copy-pasting.

### Optional: Supercharge Research with Firecrawl (Free Tier Available)

If your agent has [Firecrawl](https://www.firecrawl.dev/) available (via MCP or CLI), `SKILL.md` automatically uses it to map and scrape the startup's actual site in Phase 1 and verify primary pages in full Markdown during Phase 3—and falls back to built-in search if not.

Firecrawl offers **free starter credits** at [firecrawl.dev](https://www.firecrawl.dev/) (plenty for multiple full 4-phase diligence runs). To enable it in Claude Code or Cursor:
1. Grab a free API key from [firecrawl.dev](https://www.firecrawl.dev/).
2. Copy [`.mcp.json.example`](.mcp.json.example) to `.mcp.json` (git-ignored) and paste your key.

---

## What It Produces

| Phase | Persona | What Goes Into the Packet |
|-------|---------|---------------------------|
| 1 | **Research Analyst** | Company snapshot, market sizing, competitor table, 5–7 key pitch claims, 8–10 pre-call questions |
| 2 | **Red Team Adversary** | Adversarial claim attack across 6 domains (market, traction, team, tech/IP, unit economics, fraud), severity flags, 1–5 risk matrix |
| 3 | **Verification Unit** | Open-source web verification (`✅ Verified`, `⚠ Partial`, `❌ Unverified`, `🔍 Investigate`) and `0–100` Narrative Integrity Score |
| 4 | **IC Advisor** | 3-minute GP brief, 8 call trap questions (`[Q] \| [TESTS] \| [RED FLAG ANSWER]`), term sheet protections, `GO 🟢 / HOLD 🟡 / PASS 🔴` signal |

Every run outputs:
- `output/<slug>/<slug>-vc-intel.html` — standalone dark-mode tabbed viewer with severity cards, signal badges, and one-click **PDF export**
- `output/<slug>/<slug>-vc-intel.md` — full Markdown packet
- `output/<slug>/phase-1.md` .. `phase-4.md` + `packet.json`

---

## Project Structure

```text
├── SKILL.md                  # Universal 4-phase workflow for coding/desktop agents
├── CLAUDE.md                 # Auto-loaded pointer for Claude Code / Claude Desktop
├── AGENTS.md                 # Auto-loaded pointer for Codex / Cursor / Antigravity
├── phases/
│   ├── 1-brief.md            # Phase 1 prompt spec
│   ├── 2-red-team.md         # Phase 2 adversarial prompt spec
│   ├── 3-verify.md           # Phase 3 web verification prompt spec
│   └── 4-packet.md           # Phase 4 IC packet prompt spec
├── scripts/
│   └── build-packet.py       # Bundles phase-1..4.md into standalone .html / .md / .json
├── index.html                # Single-file UI (auto-boots preloaded packets OR runs via API)
├── vercel.json               # Optional: Vercel routing + security headers
└── api/
    └── research.js           # Optional: Vercel Edge Function for hosted API demos
```

---

## Optional: Deploy Hosted Web Demo on Vercel

If you want to host a public browser version with your own API key (`LLM_API_KEY`, `LLM_BASE_URL`, `LLM_MODEL`, `LLM_SITE_URL`), `index.html` and `api/research.js` still work out of the box on Vercel with SSE streaming, honeypot bot protection, a 40K-character cap, and 16-call IP rate limiting.

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/UhthredB/Taylor)

---

## License

Private and confidential. Internal use only.
