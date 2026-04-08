---
title: "Product Brief Distillate: DndMaster"
type: llm-distillate
source: "product-brief-DndMaster.md"
created: "2026-03-28"
purpose: "Token-efficient context for downstream PRD creation"
---

# DndMaster Product Brief Distillate

## Core Product Definition

- **Product:** AI-first campaign knowledge platform for TTRPG game masters — D&D first vertical
- **Working title:** DndMaster
- **Core thesis:** "Record your sessions, import your notes, and watch your campaign come to life — a living visual knowledge base that builds itself, so nobody takes notes and the DM always knows what's next."
- **AI-first, not AI-optional:** Every uploaded artifact goes through multi-lens extraction by default. Users *could* just store files, but they'd miss the point — like using Spotify as a file browser.
- **Centralized campaign hub:** Not just pipeline input — the DM's single source of truth for ALL campaign materials (maps, spreadsheets, handouts, etc.), whether or not they get graph-extracted.
- **Aha moment:** All your campaign knowledge in one place, and you can just ask it anything. Session prep, recall, "who was that guy" are all expressions of this.

## Three-Part Moat

1. **Zero-effort ingestion** — any artifact format, AI structures it automatically, campaign-specific vocabulary learned over time
2. **Graph-native knowledge** — fact-level provenance, typed relationships, temporal supersession, DM-secret visibility filtering
3. **Visual campaign experience** — interactive graphs, timelines, entity explorers (post-MVP fast follow, not launch differentiator)
- Launch differentiator #3 is actually **DM-secret visibility filtering** — no competitor has fact-level access control with in-game reveal lifecycle

## Feature Inventory (Categorized)

### A. Capture & Ingestion (10 features)
- A1: Artifact upload (DM notes, OneNote, Google Docs, PDFs, photos of handwritten notes, lore handouts)
- A2: Transcript upload from any source
- A3: Backfill existing campaigns — day-one value for campaigns in progress
- A4: Discord bot plugin — joins voice channel, captures per-user audio streams, delivers transcript
- A5: Google Meet extension — Chrome extension captures session audio with speaker diarization
- A6: Mic assignment — one-time setup, handles shared-mic with AI diarization
- A7: DM fact correction — mark any fact inaccurate, provide correction, supersedes old fact with audit trail
- A8: Fact provenance drill-down — click any fact to see source chunk and original text
- A9: DM injection — add authoritative facts directly as first-class evidence
- A10: Canonical name approval — surfaces unknown proper nouns, DM confirms spelling, builds campaign dictionary

### B. Knowledge Graph Engine (7 features)
- B1: Multi-lens extraction (domain-specific AI agents for NPCs, locations, hooks, timeline, inventory, lore, etc.)
- B2: Fact-level provenance (fact → source chunk → evidence)
- B3: Temporal supersession (active → superseded lifecycle, retcons tracked)
- B4: DM-secret visibility (fact-level filtering, reveal lifecycle: secret → partial → full)
- B5: Entity resolution (automatic deduplication — "Mal", "Maleavictus", "Maleavictus Kane" → one entity)
- B6: Relationship mapping (NPCs ↔ locations ↔ factions ↔ hooks, all queryable)
- B7: Any-artifact ingestion (not just transcripts)

### C. Visual Campaign Experience (6 features — all post-MVP)
- C1: Interactive entity graph (click-and-explore node graph)
- C2: Campaign timeline (dual-axis: real-world sessions × in-game days)
- C3: Location hierarchy (continent → region → city → building)
- C4: NPC network (faction webs, allegiances, hidden connections)
- C5: Hook tracker (active/stale/resolved plot threads)
- C6: Session drill-down (key events, NPCs, locations, items per session) — **this one IS in MVP**

### D. Inquiry & Recall (4 features at launch, 2 deferred)
- D1: Natural language query with evidence-cited answers — **MVP**
- D4: Auto session recaps — **MVP**
- D3: Player-filtered answers (character-scoped knowledge) — Phase 6
- D6: TTRPG rules query engine — Phase 6
- D2: Structured queries — **CUT** (natural language + static pages covers this)
- D5: Character journal — **CUT** (too personal, player's responsibility)

### E. DM Co-Pilot (6 features — all post-MVP Phase 5)
- E1: Session prep assistant (surface unresolved hooks, forgotten NPCs, dangling threads)
- E2: NPC/creature workshop
- E3: DM craft coaching
- E4: Encounter design (fast-follow priority)
- E5: Player behavior simulation
- E6: DM session notes generator

### F. Platform & Infrastructure (7 features at launch, 1 deferred)
- F1: Multi-tenant campaigns (pay per campaign, isolated knowledge graphs) — **MVP**
- F2: Group management (DM creates, invites players) — **MVP**
- F3: DM subscription — **MVP**
- F4: Player subscription — **MVP**
- F6: Multi-campaign per user — **MVP**
- F7: Web application — **MVP**
- F8: Mobile-friendly (responsive web) — **MVP**
- F5: Group package option — Phase 3

### G. Operations & Admin (7 features — all Phase 3)
- G1: Admin dashboard
- G2: Rollback capability
- G3: Reingest/replay
- G4: Content validation tools
- G5: Ingestion error handling
- G6: Billing management (likely off-the-shelf Stripe integration)
- G7: User account management

### H. Future / Expansion
- H1: System-agnostic (Pathfinder, CoC, Shadowrun) — Year 2
- H3: Public campaign viewer — Phase 6
- H2: Zoom plugin — **CUT**
- H4: Data export — **CUT** (data gravity is part of the moat)
- H5: API access — **CUT**
- H6: Non-TTRPG verticals — **CUT** (exploratory only)

## Release Phases

- **Phase 1 (MVP):** Ingestion + graph engine + inquiry + session drill-down + DM tools + multi-tenant web app (27 features)
- **Phase 2:** Landing page, self-service sign-up, onboarding flow, marketing content, player invite flow
- **Phase 3:** Admin dashboard, rollback, reingest, billing, user management, group package pricing
- **Phase 4:** User feedback portal
- **Phase 5:** Visual campaign experience (graph, timeline, NPC network, hook tracker) + DM Co-Pilot suite
- **Phase 6:** Player-filtered answers, TTRPG rules engine, system-agnostic expansion, public campaign viewer

## Rejected Ideas (with rationale — do not re-propose)

| Idea | Reason |
|------|--------|
| Data export / portability | Data gravity is part of the moat — not offering portability |
| Zoom plugin | Low demand, users would switch platforms |
| Character journal | Too personal — player's responsibility |
| Structured query UI | Natural language + static filtered pages covers this |
| Non-TTRPG verticals | Validated as adjacent but explicitly deferred — not roadmap material |
| API access | Not needed for launch or foreseeable future |

## Pricing Model (Detailed)

- **$50 one-time onboarding fee** — covers initial artifact backfill ingestion. May scale with volume for legacy campaigns. Acknowledged as a conversion barrier — monitor early data.
- **$20/mo DM base** — full access: upload, ingest, query, corrections, injection, canonical approval, DM tools
- **$5-10/mo per player** — inquiry, recaps, filtered knowledge, character-scoped views. Exact price TBD.
- **Table incentive:** DM cost decreases as players join: -$5 at 2 players, -$5 at 4 players, -$5 at 6 players

### Table ARPU Examples

| Table Size | DM Cost | Player Revenue (@ $5) | Player Revenue (@ $10) | Total ARPU |
|------------|---------|----------------------|------------------------|------------|
| DM only | $20/mo | — | — | $20/mo |
| DM + 2 | $15/mo | $10 | $20 | $25-35/mo |
| DM + 4 | $10/mo | $20 | $40 | $30-50/mo |
| DM + 6 | $5/mo | $30 | $60 | $35-65/mo |

### Competitor Pricing

| Product | Price | Model |
|---------|-------|-------|
| Archivist | $10-60/mo | Audio → flat recaps + chatbot |
| SessionKeeper | $4-25/mo | Audio → speaker ID → flat wiki |
| GM Assistant | ~$9/mo | Audio → notes (key features "upcoming") |
| Loreify | Paid (unpublished) | Audio → structured notes (~250 users) |
| World Anvil | $7+/mo | Manual wiki, explicitly anti-AI |
| Kanka | Free/$5+/mo | Manual wiki |
| LegendKeeper | $9/mo | Manual wiki + maps |

## Competitive Analysis

### Whitespace (Nobody Does This)
- Graph-native entity storage with typed relationships
- Evidence provenance per fact (which source, which chunk)
- DM-secrets visibility filtering at the fact level
- Temporal supersession (active → superseded fact lifecycle)
- Cross-session entity continuity at the fact level (not summary level)
- Source text stored alongside derived facts for verification

### Competitor Gaps
- **Archivist** — flat RAG over summaries, no graph, no provenance, no visibility filtering. Closest competitor — fast follower threat.
- **SessionKeeper** — flat wiki, no provenance, pricing complaints ("rather insane" for what's delivered)
- **Loreify** — notes only, no persistent KB, small user base (~250), unproven PMF
- **LoreKeeper.ai** — new entrant, markets "deep lore insights" but appears flat transcript storage underneath
- **World Anvil** — 100% manual, explicitly anti-AI, "overwhelming" UI, feature bloat. Large frustrated user base ripe for conversion.
- **Kanka** — manual wiki, generous free tier creates pricing pressure

## Market Data

- TTRPG market: ~$2.3B in 2026, projected $6.3B by 2035 (11.88% CAGR)
- 50M+ active players worldwide; D&D commands 41% market share
- ~70% of players engage weekly — recurring pain cadence
- 18-35 age cohort: 46% of players — digital-native, AI-comfortable
- North America: 41% of global market
- DM-to-player ratio: ~1:4 to 1:6 → actual DM TAM is ~8-12M globally
- Realistic ICP (ongoing campaigns, willing to pay, sufficient lore volume): estimated 500K-2M worldwide

## User Personas

### Customer-Facing

| Persona | Role | Primary Need | Access Level |
|---------|------|-------------|-------------|
| DM / Game Master | Campaign owner, buyer | Ingest artifacts, prep sessions, manage campaign, full visibility | Full |
| Player | Participant, accessed through DM | Recall, character-scoped knowledge, between-session engagement | Filtered |

### Marketing Personas (Three Entry Points)
1. **The DM** — "Your campaign is queryable. Just ask."
2. **The Note-Taker** — "You're free. Nobody takes notes anymore."
3. **The Player** — "Stop asking your DM — just ask DndMaster."

### Internal / Operational (Phase 3+)

| Persona | Role | Primary Need |
|---------|------|-------------|
| Support Admin | Technical operations | Replay/reingest failed jobs, rollback, diagnostics |
| Customer Support | Account management | Billing, refunds, subscriptions |

## Player Value Proposition (Detailed)

Players pay $5-10/mo. Value includes:
- "Who was that NPC from session 3?" — instant answer, no bugging the DM
- Nat 20 history, spell usage tracking, combat highlights
- Item tracking — who's carrying what
- Unresolved hooks to explore
- World lore on demand (races, locations, factions)
- Auto session recaps before each game
- Character-scoped visibility — only what their character knows, no spoilers
- **Core pitch: stop asking your DM — just ask DndMaster**

## Social Media Research — Real User Quotes

### Note-Taking Pain
- "I think I'm the worst note taking DM ever. We had a 3hr session and I wrote 14 words." (D&D Beyond Forums)
- "It has to be something I can do with like two clicks, or I'll never use it." (EN World)
- "I had to clean it up for name spelling, conflation of character/player names, and a bunch of redundancy." — on AI summaries (EN World)

### Lore Tracking Pain
- "Both of them will have many features that will just overwhelm you before you realize you don't need them." — on World Anvil/Campfire (D&D Beyond)
- "The UI should not require hours of videos to navigate" (D&D Beyond)
- "My players don't care to look at it" — DMs build wikis players never read (D&D Beyond)

### DM Prep Pain
- 29% of DMs spend 3+ hours prepping for a 4-hour game (SlyFlourish survey, 3,663 DMs)
- "Most of my prep is reviewing where they were, what they were doing, and referencing my outlines" — continuity reconstruction, not creation (D&D Beyond)
- "I used to prep like 10-12 hours each week, easy... Once I started burning myself out" (D&D Beyond)

### AI Tool Sentiment
- "Processing time is brutal — took over 30+ minutes to process my audio" — on GM Assistant (EN World)
- "Can't share summaries with players — no sharing function at all" — on Saga20 (EN World)
- "Something that records and summarizes... yes please." — clear appetite, conditional on low friction (EN World)
- Player/character name confusion is the #1 AI accuracy failure across all tools

### Key Themes
- Friction threshold is near-zero — tools requiring more than 2 clicks get abandoned
- DMs spend disproportionate prep time on continuity reconstruction, not content creation
- Wiki tools built for writers, not GMs — systematic feature mismatch
- Player adoption is the silent killer of DM-maintained wikis
- Strong demand signal for AI session summarization, but no tool handles campaign-specific proper nouns reliably

## Technical Context (from PoC)

- **Graph DB:** Neo4j 5 Community (Docker). 4 node types: Entity, Domain, Fact, Evidence + Chunk. Scales comfortably to 1,000 sessions.
- **Provenance chain:** Fact → DERIVED_FROM → Chunk → HAS_CHUNK ← Evidence. Source text queryable from graph without file reads.
- **Multi-tenant architecture:** Separate Neo4j containers per campaign, single MCP server with campaign param routing. True data isolation.
- **11 lens agents:** 9 domain-owning (pc, npc, location, lore, hook, timeline, inventory, dm-secrets, pc-moments) + 2 cross-cutting (knowledge-boundary, party-status). One agent = one lens is the hardest architectural constraint.
- **PoC scale:** 2 live campaigns, 60+ evidence sources, 1,614 facts, 318 entities, 367 chunks, 2,900 DERIVED_FROM edges.
- **Benchmark results:** 59 questions against 2,366 facts. Sonnet: 50/57 complete, 0 wrong. Opus: 47/57 complete, 1 wrong. Near-zero hallucination rate — differentiator is traversal depth.
- **Pipeline architecture open:** Current PoC uses Claude Code skill-based orchestrator. LangGraph sketch exists. Deterministic Python runner proposed. Neither is production-built.
- **STT partners identified:** Deepgram, AssemblyAI. Shared-mic diarization is a hard problem requiring AI contextual reasoning.

## Risks & Open Questions

### High Priority
- **Unit economics:** What does it cost to ingest one session with 11 lenses? Drives everything. Must be answered before pricing is finalized.
- **Transcription accuracy:** Fantasy vocabulary, accents, shared mics cause systematic errors. Canonical name approval mitigates but doesn't eliminate.
- **Retention cliff:** Value compounds over sessions. Users who churn before 10 sessions never experience the moat. Onboarding speed is critical.
- **AI accuracy/hallucination:** If extraction gets NPCs wrong mid-session in front of players, trust collapses immediately. DM correction workflow must surface errors early.
- **Privacy/data sensitivity:** Campaign transcripts contain real voices, personal jokes, off-topic conversation. GDPR, consent, data retention questions unaddressed.

### Medium Priority
- **WotC/D&D Beyond platform risk:** 13M+ accounts, could bundle AI notes at near-zero marginal cost.
- **Anti-AI segment:** World Anvil community explicitly anti-AI. Target AI-comfortable DMs (18-35).
- **$50 onboarding barrier:** Unusual for SaaS, may suppress trial conversion. Monitor early data.
- **LLM provider dependency:** Pricing, availability, and model deprecation outside DndMaster's control.
- **DM-secret visibility failure:** Player seeing DM-only content is campaign-spoiling. Trust-destroying event.
- **"Just use Obsidian + ChatGPT" objection:** Sophisticated DMs have ad hoc solutions. Must demonstrate qualitative superiority.

### Open Questions
1. Player pricing: $5 or $10/mo? Included with DM sub or separate?
2. Free tier: first campaign free with limited sessions? Depends on unit economics.
3. Lens optimization: which lenses are essential vs. premium? Can quality hold with fewer?
4. Multi-model strategy: Opus for extraction, Sonnet for inquiry? Quality-cost tradeoff?
5. CAC estimate: no data yet. TTRPG communities are resistant to paid tools — conversion rate likely low single-digit %.
6. Production architecture: LangGraph vs custom Python vs other orchestration.
7. Campaign lifecycle churn: campaigns end naturally (party dissolves, DM burnout). How to convert surviving DMs to new campaign subscriptions?
8. Product name: "DndMaster" is a working title.

## Positioning Notes

- **Position against the DM's memory, not other tools** — the real incumbent is the DM's brain + a Google Doc. More emotionally resonant than feature comparisons.
- **Legacy campaign premium onboarding** — DMs with 2-5 years of history are highest-pain, highest WTP. Bulk backfill could command premium above $50.
- **"Infrastructure, not a tool"** — a DM with 50 sessions ingested has an irreplaceable artifact. Position as "the canonical record of your campaign" to justify pricing and make churn feel like loss.
- **Prep time reduction as future marketing metric** — study before/after prep time once user base exists.

## Team

- Two technical co-founders, both can ship code
- Founder 1 (Leonard): marketing + product + engineering
- Founder 2: sales strength + engineering
- Target: MVP in 1-2 months (3 months worst case), heavy marketing at launch
- Success targets: 100 campaigns (3mo), 500 (6mo), 1,500 (12mo)
