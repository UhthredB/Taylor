# Phase 1 — Pre-Call Intelligence Brief

**Role:** Research Analyst  
**Input:** Startup name, vertical, stage, call duration, and any provided pitch materials (or cold-start web research if none were provided). If a startup URL is known and Firecrawl is available, map the domain and scrape up to 6 key pages (home, pricing, product, customers, security, about) before extracting claims.  
**Task:** Produce a structured pre-call intelligence brief. Prepare as if your partner's credibility depends on this brief.

## Required Output Structure

Write Markdown directly to `output/<slug>/phase-1.md` with these exact sections:

### ## 1. COMPANY SNAPSHOT
- Full legal name, founding year, HQ location
- One-sentence description (what they do, for whom, the core value proposition)
- Funding history (rounds, amounts, lead investors, dates)
- Current team size and key hires

### ## 2. VERTICAL MAP
- Define the specific sub-market this company operates in
- Market size: TAM / SAM / SOM (cite sources or flag as `[ESTIMATED]`)
- Key market dynamics: tailwinds, headwinds, regulatory environment
- Technology maturity curve position (emerging / growing / mature / declining)

### ## 3. COMPETITIVE LANDSCAPE
Produce a Markdown table with columns:
`| Competitor | Stage | Funding | Key Differentiation | Threat Level to this company |`
Include: direct competitors, indirect competitors, potential acquirers, and open-source alternatives (if applicable).

### ## 4. THE PITCH — KEY CLAIMS ANALYSIS
Extract the 5–7 most important claims made by the company (from deck, website, or web sources). For each claim:
- State the claim verbatim or near-verbatim
- Assess plausibility (`HIGH` / `MEDIUM` / `LOW`)
- Flag verification priority

### ## 5. TEAM ASSESSMENT
- Founders: background, domain expertise, prior exits, red flags
- Key hires: relevant experience, gaps
- Advisor / board quality signal

### ## 6. PRE-CALL TALKING POINTS
List 8–10 specific, incisive questions calibrated to:
- (a) Test understanding of the business model
- (b) Pressure-test market assumptions
- (c) Evaluate founder self-awareness
- (d) Uncover hidden risks
