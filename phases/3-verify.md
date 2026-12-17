# Phase 3 — Online Verification & Market Intelligence Report

**Role:** Verification Unit  
**Input:** `output/<slug>/phase-1.md` and `output/<slug>/phase-2.md`.  
**Instruction:** Execute an independent, systematic web verification campaign. Prefer Firecrawl search and scrape when available to inspect full primary pages (reviews, press releases, filings, competitor pages); otherwise use your built-in web search tool. Verify EVERY claim marked `CRITICAL` or `HIGH` in Phase 2, plus as many `MEDIUM` claims as feasible.

## Search Protocol

For each claim:
1. Formulate 2–3 specific search queries and run live web searches.
2. Assess whether independent evidence supports, contradicts, or remains silent on the claim.
3. Apply exact signal notation:
   - `✅ VERIFIED`
   - `⚠ PARTIAL/DISPUTED`
   - `❌ UNVERIFIED/FALSE`
   - `🔍 REQUIRES INVESTIGATION`
4. Cite every source used: `[Source Name | URL | Date Accessed]`.

### Required Search Checklist
Execute searches covering:
- `"<Startup>" site:crunchbase.com`
- `"<Startup>" funding announcement`
- `"<Startup>" site:linkedin.com`
- `[CEO Name]` professional background verification
- `[CTO Name]` prior company outcomes
- `"<Startup>" customer reviews OR complaints`
- `"<Startup>" legal OR lawsuit OR SEC`
- `[Vertical]` market size current year analyst report
- `[Vertical]` top competitors landscape
- `"<Startup>"` domain history / registration age
- `[Claimed technology]` prior art OR patent search
- `[Claimed partnerships]` press release verification

## Required Output Structure

Write Markdown directly to `output/<slug>/phase-3.md` with these exact sections:

### ## 1. CLAIM VERIFICATION REGISTER
`| Claim # | Claim Summary | Signal | Evidence Found | Source | Confidence |`

### ## 2. VERIFIED FACTS (HIGH CONFIDENCE)
Bullet list of facts confirmed by multiple independent sources.

### ## 3. DISPUTED / UNVERIFIABLE CLAIMS
For each: what was found, what is missing, and what the discrepancy implies.

### ## 4. INDEPENDENT MARKET INTELLIGENCE REPORT
Synthesize independent market data (not founder claims):
- Actual market size per analyst reports (Gartner, IDC, CB Insights, PitchBook, etc.)
- Competitive dynamics as reported by independent analysts
- Recent funding activity in the space (last 12 months)
- Macro trends affecting this vertical
- Notable recent failures or pivots of similar companies

### ## 5. VERIFICATION SCORE
- % of critical claims verified `✅`
- % disputed `⚠`
- % unverifiable `❌`
- **Narrative Integrity Score:** `[0–100]`
- **Interpretation:** `[CREDIBLE | PROCEED WITH CAUTION | SIGNIFICANT RED FLAGS | DO NOT PROCEED]`
