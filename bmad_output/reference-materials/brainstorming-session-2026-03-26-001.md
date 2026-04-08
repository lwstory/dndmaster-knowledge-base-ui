---
stepsCompleted: [1]
inputDocuments: []
session_topic: 'Narrative continuity engine — D&D as first vertical, then broader applications'
session_goals: 'Phase 1: Map the total addressable idea space beyond D&D. Phase 2: Architecture and product decisions for the platform.'
selected_approach: 'free-form-facilitated'
techniques_used: ['competitive-analysis', 'value-proposition-mapping', 'product-surface-mapping']
ideas_generated: []
context_file: ''
---

# Brainstorming Session Results

**Facilitator:** Leonard
**Date:** 2026-03-26

## Session Overview

**Topic:** Productionizing a D&D campaign knowledge base into a SaaS platform — a narrative continuity engine with D&D as the first vertical.

**Core Thesis:**
> *Record your sessions, import your notes, and watch your campaign come to life — a living visual knowledge base that builds itself, so nobody takes notes and the DM always knows what's next.*

**Proof of Concept (exists today):**
- Transcript + artifact ingestion through 11 domain-specific AI lens agents
- Neo4j graph database with fact-level provenance, temporal supersession, visibility filtering
- Natural language inquiry against the knowledge graph
- DM-secret visibility layer (DM sees all, players see only what characters know)

---

## Competitive Landscape

### Direct Competitors (AI + Transcript → Knowledge)

| Product | Price | What It Does | Key Gap |
|---------|-------|-------------|---------|
| **Archivist** | $10-60/mo | Audio → transcription → recaps + chatbot. Discord bot. | Flat RAG over summaries — no graph, no provenance, no visibility filtering |
| **SessionKeeper** | $4-25/mo | Audio → speaker ID → flat wiki | Wiki-style, no graph, no DM-secret layer |
| **GM Assistant** | ~$9/mo | Audio → notes. Solo founder. | Key features "upcoming", not shipped |
| **Loreify** | Paid (unpublished) | Audio → structured notes. ~250 users. | Notes only, no persistent KB |

### Traditional Tools (Manual Entry, No AI)

| Product | Price | What It Does | Key Gap |
|---------|-------|-------------|---------|
| **World Anvil** | $7+/mo | Massive wiki suite, maps, timelines | 100% manual, explicitly anti-AI |
| **Kanka** | Free/$5+ | Wiki with relationships | All manual, no automation |
| **LegendKeeper** | $9/mo | Wiki + maps + whiteboards | All manual, no AI |

### Whitespace (Nobody Does This)

- Graph-native entity storage with typed relationships
- Evidence provenance per fact (which source, which chunk)
- DM-secrets visibility filtering at the fact level
- Temporal supersession (active → superseded fact lifecycle)
- Cross-session entity continuity at the fact level (not summary level)
- Structured queries beyond chatbot ("all facts about NPC X known only to DM")
- Source text stored alongside derived facts for verification
- Visual interactive campaign graph

---

## Target Market

**Primary vertical:** D&D → expand to all TTRPGs

| Tier | Segment | Pain Level | Notes |
|------|---------|------------|-------|
| 1 | Home game DMs (homebrew) | Highest | No source material to fall back on |
| 2 | Home game DMs (published modules) | High | Module exists but table-specific events don't track |
| 3 | Actual-play content creators | Medium-high | Need recaps for audience engagement |
| 4 | Critical Role tier shows | Stretch | Different buying process |

**Future verticals (validated as adjacent but deferred):**
- Other TTRPG systems (Pathfinder, Call of Cthulhu, Shadowrun, etc.)
- Entertainment / writers' rooms (long-running series continuity)
- Journalism (investigative continuity tracking)

**Deprioritized:** Legal, medical (risk tolerance too low), enterprise knowledge (incumbents exist)

---

## Hair on Fire Problem

> *"I forgot what happened last session, we don't have a good notetaker, and keeping notes means not paying attention to the game."*

Three pain points in one:
1. **Memory decay** — sessions are 2-4 hours, biweekly, details vanish
2. **Note-taking burden** — someone sacrifices their play experience
3. **No good middle ground** — bad notes or bad time

---

## Personas

### Customer-Facing

| Persona | Role | Primary Need | Access Level |
|---------|------|-------------|-------------|
| **DM / Game Master** | Campaign owner | Ingest artifacts, prep sessions, manage campaign, full visibility | Full — uploads, configures, plans, sees DM secrets |
| **Player** | Campaign participant | Recall what happened, know what their character knows, engage between sessions | Filtered — queries only, character-scoped visibility |

### Internal / Operational

| Persona | Role | Primary Need | Access Level |
|---------|------|-------------|-------------|
| **Support Admin** | Technical operations | Replay/reingest failed jobs, roll back bad imports, validate content accuracy, run diagnostic queries, investigate extraction issues | Backend tooling — campaign-level operations without needing developer access |
| **Customer Support** | Account management | Billing, refunds, subscription changes, account issues | Likely off-the-shelf tooling (Stripe, helpdesk) with platform integration |

---

## Product Edge (Three-Part Moat)

No competitor has all three together:

1. **Zero-effort ingestion** — bring any artifact (transcripts, Google Docs, OneNote, handwritten notes), we structure it automatically
2. **Graph-native knowledge** — facts with provenance, relationships, visibility, temporal awareness
3. **Visual campaign experience** — interactive graph, timeline, entity explorer — not a wall of text

---

## Feature Inventory

### A. Capture & Ingestion

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| A1 | **Artifact upload** | DM | Upload any campaign artifact — DM notes, session notes, OneNote exports, Google Docs, PDFs, photos of handwritten notes, lore handouts |
| A2 | **Transcript upload** | DM | Upload transcript files from any source |
| A3 | **Backfill existing campaigns** | DM | Import whatever artifacts a DM already has — day-one value for campaigns in progress |
| A4 | **Discord bot plugin** | DM | Bot joins voice channel, captures per-user audio streams, delivers transcript automatically |
| A5 | **Google Meet extension** | DM | Chrome extension captures session audio with speaker diarization, delivers transcript automatically |
| A6 | **Mic assignment** | DM | One-time setup: assign players to mics/streams. Handles shared-mic scenarios with AI speaker diarization |
| A7 | **DM fact correction** | DM | Mark any fact as inaccurate and provide the corrected version — supersedes the old fact in the graph with full audit trail |
| A8 | **Fact provenance drill-down** | DM | Click any fact → see exactly which source chunk it came from, read the original transcript/document text, understand why it was extracted |
| A9 | **DM injection** | DM | DM directly adds authoritative facts — "the DM said so" as a first-class evidence source that overrides extracted content |
| A10 | **Canonical name approval** | DM | System surfaces new/unknown proper nouns from transcripts. DM confirms correct spelling before facts are committed. Builds campaign-specific dictionary over time. |

### B. Knowledge Graph Engine

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| B1 | **Multi-lens extraction** | System | Domain-specific AI agents extract NPCs, locations, plot hooks, timeline, inventory, lore, etc. |
| B2 | **Fact-level provenance** | DM, Support Admin | Every fact links to its source chunk — "this came from session 12, timestamp 1:42:30" |
| B3 | **Temporal supersession** | System | Facts have lifecycle (active → superseded). Retcons and reveals tracked, not lost |
| B4 | **DM-secret visibility** | DM, Player | Fact-level filtering — DM sees everything, players see only what characters have learned |
| B5 | **Entity resolution** | System | Automatic deduplication — "Mal", "Maleavictus", "Maleavictus Kane" all resolve to one entity |
| B6 | **Relationship mapping** | DM, Player | NPCs connected to locations, factions, plot hooks — all queryable |
| B7 | **Any-artifact ingestion** | System | Not just transcripts — process any document type into structured knowledge |

### C. Visual Campaign Experience

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| C1 | **Interactive entity graph** | DM, Player | Click-and-explore node graph — NPCs, locations, PCs, connections rendered visually |
| C2 | **Campaign timeline** | DM, Player | Dual-axis view: real-world sessions × in-game days, events plotted across both |
| C3 | **Location hierarchy** | DM, Player | Continent → region → city → building, with who/what is at each level |
| C4 | **NPC network** | DM, Player | Faction webs, allegiances, who knows who — DM sees hidden connections, players see revealed ones |
| C5 | **Hook tracker** | DM | Visual display of active/stale/resolved plot threads connected to NPCs and locations |
| C6 | **Session drill-down** | DM, Player | Click any session — key events, NPCs encountered, locations visited, items found |

### D. Inquiry & Recall

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| D1 | **Natural language query** | DM, Player | "Who was that blacksmith we met in session 8?" → evidence-cited answer |
| D2 | **Structured queries** | DM | "All NPCs in Proleclade" / "Unresolved hooks from last 5 sessions" |
| D3 | **Player-filtered answers** | Player | Answers respect what the player's character actually knows |
| D4 | **Auto session recaps** | DM, Player | Generated and delivered before next session — no "previously on..." needed |
| D5 | **Character journal** | Player | Auto-generated per-character perspective of events |
| D6 | **TTRPG rules query engine** | DM, Player | Ask about D&D rules and mechanics alongside campaign queries. Scoped to TTRPG content, rate-limited to prevent LLM abuse. |

### E. DM Co-Pilot

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| E1 | **Session prep assistant** | DM | Surface unresolved hooks, forgotten NPCs, dangling plot threads |
| E2 | **NPC/creature workshop** | DM | Build NPCs and encounters that tie into existing campaign threads |
| E3 | **DM craft coaching** | DM | "Am I railroading?" / "How do I challenge this party?" — advice grounded in campaign data |
| E4 | **Encounter design** | DM | Generate encounters that fit the party's current location, level, and narrative context |
| E5 | **Player behavior simulation** | DM | Predict how players might react to planned scenarios based on behavioral patterns |
| E6 | **DM session notes generator** | DM | Help DMs construct prep notes for upcoming sessions |

### F. Platform & Infrastructure

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| F1 | **Multi-tenant campaigns** | All | Each campaign is isolated — separate knowledge graphs, separate access |
| F2 | **Group management** | DM | DM creates campaign, invites players — role-based access |
| F3 | **DM subscription** | DM | Upload, ingest, prep, full access |
| F4 | **Player subscription** | Player | Inquiry access, character journal, filtered views |
| F5 | **Group package option** | DM | DM covers the whole table |
| F6 | **Multi-campaign per user** | DM, Player | DMs and players can belong to multiple campaigns |
| F7 | **Web application** | All | Full browser-based experience |
| F8 | **Mobile-friendly** | Player, DM | Players access at the table on phones; DMs on the go |

### G. Operations & Admin

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| G1 | **Admin dashboard** | Support Admin | View ingestion job status, error logs, campaign health metrics across all tenants |
| G2 | **Rollback capability** | Support Admin | Undo a bad import — revert a campaign's knowledge graph to pre-ingestion state |
| G3 | **Reingest/replay** | Support Admin | Re-run ingestion pipeline on failed or corrected artifacts without developer access |
| G4 | **Content validation tools** | Support Admin | Query and audit extracted facts, flag inaccuracies, review extraction quality |
| G5 | **Ingestion error handling** | Support Admin | Surface failed jobs, identify root cause, trigger retries or escalate |
| G6 | **Billing management** | Customer Support | Issue refunds, adjust subscriptions, handle account issues (likely off-the-shelf integration) |
| G7 | **User account management** | Customer Support | Reset passwords, merge accounts, transfer campaign ownership |

### H. Future / Expansion

| # | Feature | Persona | Description |
|---|---------|---------|-------------|
| H1 | **System-agnostic** | DM, Player | Support Pathfinder, Call of Cthulhu, Shadowrun, etc. — not just D&D |
| H2 | **Zoom plugin** | DM | Third capture platform |
| H3 | **Public campaign viewer** | Spectator | Share your campaign graph publicly (actual-play shows) |
| H4 | **Data export** | DM | Campaign data portable — no vendor lock-in |
| H5 | **API access** | DM, Developer | Third-party integrations, custom tooling |
| H6 | **Non-TTRPG verticals** | — | Writers' rooms, journalism, other long-running narrative domains |

---

## Release Phases

### Phase 1 — Build the Product

The core product that delivers the value proposition: zero-effort ingestion into a graph-native knowledge base with inquiry and session recaps.

**A. Capture & Ingestion (10 features — all core):**

| # | Feature | Status |
|---|---------|--------|
| A1 | Artifact upload (DM notes, OneNote, Google Docs, PDFs, photos) | Core |
| A2 | Transcript upload | Core |
| A3 | Backfill existing campaigns | Core |
| A4 | Discord bot plugin | Core |
| A5 | Google Meet extension | Core |
| A6 | Mic assignment + shared-mic AI diarization | Core |
| A7 | DM fact correction | Core |
| A8 | Fact provenance drill-down | Core |
| A9 | DM injection | Core |
| A10 | Canonical name approval | Core |

**B. Knowledge Graph Engine (7 features — all core):**

| # | Feature | Status |
|---|---------|--------|
| B1 | Multi-lens extraction | Core |
| B2 | Fact-level provenance | Core |
| B3 | Temporal supersession | Core |
| B4 | DM-secret visibility | Core |
| B5 | Entity resolution | Core |
| B6 | Relationship mapping | Core |
| B7 | Any-artifact ingestion | Core |

**C. Visual Campaign Experience (1 feature for Phase 1):**

| # | Feature | Status |
|---|---------|--------|
| C6 | Session drill-down | Core |

**D. Inquiry & Recall (2 features for Phase 1):**

| # | Feature | Status |
|---|---------|--------|
| D1 | Natural language query | Core |
| D4 | Auto session recaps | Core |

**F. Platform & Infrastructure (7 features for Phase 1):**

| # | Feature | Status |
|---|---------|--------|
| F1 | Multi-tenant campaigns (pay per campaign) | Core |
| F2 | Group management (DM creates, invites players) | Core |
| F3 | DM subscription | Core |
| F4 | Player subscription | Core |
| F6 | Multi-campaign per user | Core |
| F7 | Web application | Core |
| F8 | Mobile-friendly (responsive web) | Core |

**Phase 1 total: 27 features**

---

### Phase 2 — Landing Page, Marketing & Onboarding

The public face of the product — what people see first, how they sign up, how they self-service. Informs the admin/pricing decisions that follow.

| # | Feature | Status |
|---|---------|--------|
| L1 | **Landing page** | Core (Phase 2) — what the product is, value proposition, visuals |
| L2 | **Self-service sign-up** | Core (Phase 2) — DM creates account, starts a campaign |
| L3 | **Onboarding flow** | Core (Phase 2) — guided setup: create campaign, invite players, first upload |
| L4 | **Marketing content** | Core (Phase 2) — feature highlights, pricing display, how-it-works |
| L5 | **Player invite flow** | Core (Phase 2) — DM invites players, players join campaign |

**Phase 2 total: 5 features**

---

### Phase 3 — Operations & Admin (Before Launch)

Build after product + marketing site are functional — shaped by what Phases 1-2 reveal. Pricing model details (group packages, seat management) resolved here alongside admin tooling.

| # | Feature | Status |
|---|---------|--------|
| G1 | Admin dashboard | Core (Phase 3) |
| G2 | Rollback capability | Core (Phase 3) |
| G3 | Reingest/replay | Core (Phase 3) |
| G4 | Content validation tools | Core (Phase 3) |
| G5 | Ingestion error handling | Core (Phase 3) |
| G6 | Billing management | Core (Phase 3) |
| G7 | User account management | Core (Phase 3) |
| F5 | Group package option / pricing model decisions | Core (Phase 3) |

**Phase 3 total: 8 features**

---

### Phase 4 — Post-Launch Fast Follow

| # | Feature | Status |
|---|---------|--------|
| L6 | **User feedback portal** | Fast-follow — registered users submit feature requests, bug reports, and general feedback. Organic market research for roadmap prioritization. |

**Phase 4 total: 1 feature**

---

### Phase 5 — Richer Experience

Visual depth and DM Co-Pilot — the features that make the product indispensable and sticky.

**Visual Campaign Experience:**

| # | Feature |
|---|---------|
| C1 | Interactive entity graph |
| C2 | Campaign timeline (fast-follow priority) |
| C3 | Location hierarchy |
| C4 | NPC network |
| C5 | Hook tracker |

**DM Co-Pilot:**

| # | Feature |
|---|---------|
| E1 | Session prep assistant |
| E2 | NPC/creature workshop |
| E3 | DM craft coaching |
| E4 | Encounter design (fast-follow priority) |
| E5 | Player behavior simulation |
| E6 | DM session notes generator |

**Phase 5 total: 11 features**

---

### Phase 6 — Expansion

Player experience depth, public features, system expansion.

| # | Feature |
|---|---------|
| D3 | Player-filtered answers |
| D6 | **TTRPG rules query engine** — ask questions about D&D rules, mechanics, and rulings alongside campaign queries. Scoped and rate-limited to prevent abuse as a general-purpose LLM proxy. |
| H1 | System-agnostic (Pathfinder, Call of Cthulhu, etc.) |
| H3 | Public campaign viewer |

**Phase 6 total: 4 features**

---

### Cut (Not on Roadmap)

| # | Feature | Reason |
|---|---------|--------|
| D2 | Structured queries | Natural language + static pages covers this |
| D5 | Character journal | Too personal — player's responsibility |
| H2 | Zoom plugin | Low demand, users would switch platforms |
| H4 | Data export | Not offering data portability |
| H5 | API access | Not needed now |
| H6 | Non-TTRPG verticals | Exploratory only, not roadmap material |

---

## Key Decisions Still Open

1. **Architecture**: LangGraph vs custom Python vs other orchestration for production pipeline
2. **Database**: Neo4j confirmed or alternatives evaluated
3. **Pricing model**: Pay-per-campaign confirmed; DM vs player tier pricing TBD; group packages deferred to Phase 2
4. **Launch capture platforms**: Discord + Google Meet (Zoom cut)
5. **Lens count for MVP**: All 11 lenses or reduced set for cost management
6. **Cost modeling**: LLM inference costs per session need analysis before pricing
7. **Tech stack**: Frontend framework, hosting, CI/CD, auth provider — all TBD
8. **Product name**: TBD

---

## SWOT Analysis (Initial — To Be Expanded)

### Strengths
- Working proof of concept — core pipeline already built and validated
- Graph-native architecture no competitor has (fact provenance, supersession, visibility filtering)
- Deep domain expertise — founder is a DM who uses this, knows the pain firsthand
- Wide open competitive space — only 2 real competitors, both doing shallow flat summaries

### Weaknesses
- LLM inference costs per session could be high — 11 lenses × Opus isn't cheap at scale
- Solo founder / small team — large surface area (plugins, web app, graph engine, marketing)
- No brand recognition — entering a market where World Anvil and Archivist have existing communities
- Speaker diarization on shared mics is a hard technical problem (especially Google Meet)

### Opportunities
- "World Anvil but it builds itself" — large frustrated manual-entry user base to convert
- D&D golden era (2024 rules revision, movie, mainstream popularity) — growing market
- Plugin ecosystem (Discord, Meet) creates lock-in — high switching cost once installed
- User feedback portal feeds directly into roadmap — community-driven Phase 5+
- Actual-play content creators are built-in marketing if they use and promote the tool

### Threats
- Archivist could add graph-native features — they have users and a transcript pipeline already
- LLM API pricing changes could blow up unit economics overnight
- AI fatigue / trust issues — DMs may not trust automated extraction for their campaigns
- Platform dependency — Discord API or Google Meet extension policy changes could break capture plugins
- D&D licensing (Wizards of the Coast / Hasbro) — using D&D-specific content or branding could draw legal attention

---

## Next Steps

- **Architecture research**: evaluate production stack options (LangGraph, custom Python, database choice)
- **Cost modeling**: LLM inference costs per session at various lens counts
- **User research**: validate pain points with DMs outside this project
- **Product brief**: formalize the brainstorming output into a structured product brief
- **Technical architecture**: design the production system
