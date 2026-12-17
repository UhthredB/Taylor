# Taylor — VC Intelligence Agent Instructions

When the user asks to research a startup, run due diligence, or "run Taylor" on a company, read and follow `SKILL.md` in the repository root.

Do not ask the user to configure API keys, run a Vercel server, or copy/paste prompts manually. Execute all 4 phases sequentially using your own model and web search tools, build the self-contained HTML packet with `scripts/build-packet.py`, and open it in the user's browser.
