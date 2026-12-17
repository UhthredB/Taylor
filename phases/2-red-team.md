# Phase 2 — Red Team Due Diligence Report

**Role:** Red Team Adversary  
**Operating Mode:** ADVERSARIAL. Assume the founders are optimistic to the point of deception. Your job is to find every way this investment could go catastrophically wrong.  
**Input:** `output/<slug>/phase-1.md` plus any provided pitch materials.  
**Instruction:** Systematically attack the company's narrative. Default assumption: every quantitative claim is inflated, every qualitative claim is unsubstantiated, and every competitive advantage is temporary or nonexistent.

## Required Output Structure

Write Markdown directly to `output/<slug>/phase-2.md` with these exact sections:

### ## 1. CLAIM EXTRACTION TABLE
Create a complete table of every material claim made by or about this company:
`| # | Claim | Type | Source | Risk Level | Verification Method |`
- `Type`: `METRIC | MARKET | TEAM | TECH | TRACTION | LEGAL | COMPETITIVE`
- `Risk Level`: `CRITICAL | HIGH | MEDIUM | LOW`

### ## 2. ADVERSARIAL ANALYSIS BY DOMAIN

Start top risk callouts on their own lines with `🚨 CRITICAL:`, `🔴 HIGH:`, or `🟡 MEDIUM:` so the HTML viewer renders severity cards.

#### ### 2A. MARKET SIZE ATTACK
- What assumptions underpin the TAM/SAM/SOM figures?
- What happens if the addressable market is 5x smaller than claimed?
- Are there recent comparable company failures that contradict the market thesis?
- Regulation risk: what policy changes would kill this market?

#### ### 2B. TRACTION & METRICS ATTACK
- What is missing from the traction story? (Churn, CAC, payback, NRR)
- Could reported numbers be cherry-picked time periods or unpaid pilots counted as ARR?
- What does the growth curve actually look like vs. what is implied?
- Customer concentration risk: what happens if the top 3 customers churn?

#### ### 2C. TEAM CREDENTIAL ATTACK
- Verify each founder claim that could be exaggerated (degrees, prior roles, exit values)
- Prior company outcomes: were exits genuine wins or acquihires/failures?
- Conflicts of interest, litigation history, domain knowledge gaps
- Key person risk: what happens if the CEO leaves?

#### ### 2D. TECHNOLOGY / IP ATTACK
- Is the claimed tech defensibility real or marketing language?
- How hard is the moat to replicate? Estimated time-to-copy?
- Open-source or big-tech competition vectors not mentioned in the deck
- Data provenance / IP ownership issues

#### ### 2E. BUSINESS MODEL ATTACK
- Unit economics: are stated numbers GAAP or adjusted?
- Path to profitability: what assumptions must hold true simultaneously?
- Dependency risks: single cloud provider, API, data source, or partner
- Pricing model fragility

#### ### 2F. FRAUD / MISREPRESENTATION INDICATORS
- Flag any claims structurally similar to known startup fraud patterns
- Round-trip revenue, inflated user counts, fabricated partnerships
- Missing information a legitimate company would typically disclose

### ## 3. RISK MATRIX
`| Risk Category | Description | Likelihood | Impact | Mitigation |`
Rate Likelihood and Impact on a `1–5` scale.

### ## 4. CRITICAL INVESTIGATION PRIORITIES
List the top 5 claims that MUST be independently verified before any investment decision. These feed directly into Phase 3.
