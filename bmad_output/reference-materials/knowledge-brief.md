# Knowledge Brief: DndMaster Web Application PRD

**Prepared for:** BMAD PRD Facilitator
**Date:** 2026-04-07
**Purpose:** Synthesized reference for scoping the DndMaster **user application SPA** PRD

---

## 1. Product Context

**DndMaster** is an AI-first campaign knowledge platform for tabletop RPG game masters. DMs upload session transcripts, notes, lore documents, and handouts; multi-lens AI extraction structures everything into a living knowledge graph in Neo4j. Every fact has provenance, temporal lifecycle, and DM-secret visibility filtering. Players query the campaign for anything their character knows — no spoilers, no bugging the DM.

**Who it serves:**
- **Primary buyer:** DMs (game masters) — campaign owners who ingest artifacts, prep sessions, and manage knowledge
- **Secondary:** Players — join via DM invite, query character-scoped knowledge, read session recaps
- **Internal:** Support admins (operations), customer support (billing/accounts)

**Business model:** Per-campaign, per-user SaaS. $50 onboarding fee, $20/mo DM base (decreases as players join: -$5 at 2/4/6 players), $5-10/mo per player. No free tier. No unlimited tier. Stripe for payments.

**Market:** TTRPG market is $2.3B growing at 12% annually, 50M+ active players. Realistic ICP (paying DMs with ongoing campaigns): 500K-2M worldwide. Target: 100 campaigns at 3 months, 500 at 6, 1,500 at 12.

**Team:** Two technical co-founders. Leonard (product + marketing + engineering), Founder 2 (sales + engineering). MVP target: 1-2 months.

---

## 2. Existing PRD Coverage

The master PRD (dated 2026-03-28) defines **137 functional requirements across 18 capability areas** covering the **entire product** — not just the web app. These areas are:

| # | Capability Area | FR Count | Summary |
|---|----------------|----------|---------|
| 1 | Session Capture | FR1-4 | Discord/Meet capture, speaker ID, transcript delivery |
| 2 | Artifact Ingestion | FR5-16 | Upload paths, multi-lens extraction, canonical name approval, DM corrections, recap generation, retry/alerting |
| 3 | Knowledge Base | FR17-26 | Graph storage, provenance, temporal lifecycle, entity resolution, visibility filtering, Neo4j schema, lens pipeline |
| 4 | Sign-Up & Onboarding (DM) | FR27-35 | Account creation, age gating, payment, campaign init, getting-started guide, player invites |
| 5 | Sign-Up & Onboarding (Player) | FR36-39 | Invite flow, account creation, character assignment |
| 6 | Entity Pages | FR40-47 | Narrative write-ups, universal template, location hierarchy, search, pre-computed content, entity types |
| 7 | DM Campaign View | FR48-60 | Campaign selection, last session summary, pending tasks, inquiry, domain browsing, evidence/fact/canonical management, session recaps |
| 8 | Player Campaign View | FR61-67 | Character selection, scoped browsing, inquiry, backstory, recaps |
| 9 | Chat/Inquiry Interface | FR68-72 | NL questions, persistent history, visibility scoping, contextual inquiry, real-time streaming |
| 10 | Billing Management | FR73-83 | Subscription management, payment methods, campaign activation, per-user per-campaign billing |
| 11 | User Settings | FR84-90 | Contact info, campaigns, roster, notifications, privacy, speaker config |
| 12 | Marketing Site | FR91-96 | Landing page, pricing, about, contact, SEO, CTAs |
| 13 | Ingestion Review Workflow | FR97-103 | Session numbering, default visibility, DM approval gate, fact override |
| 14 | Entity Management | FR104-108 | Canonical entities, aliases, merge, split |
| 15 | Campaign Management | FR109-116 | Create/archive/delete campaigns, character/role assignment, multi-campaign |
| 16 | Account Management | FR117-121 | Email identity, auth, password reset, notifications |
| 17 | Security & Content | FR122-132 | Query scoping, rate limiting, prompt injection, malware scan, file validation, content disclaimer, GDPR, LLM portability |
| 18 | Notifications | FR133-137 | Email for ingestion, recaps, pending actions, invites; text opt-in |

**What the master PRD does NOT cover:** Extended player tooling (character optimization, roleplay coaching, combat analysis), extended DM tooling (session builder, world crafting, NPC name bank, encounter design, NPC workshop, plot tracker, recap editing), and the detailed UX/interaction design for the user application SPA.

---

## 3. Web App Scope

The system comprises **three separate SPAs**: marketing site, user application (THIS PRD), and admin dashboard.

**This PRD covers the user application SPA** — the paid product DMs and players use after login. From the app-vision document, the core experience is:

### Core Experience
1. **Campaign Landing** — last session executive summary front and center, inquiry chat panel with character image backdrop (conversational bubbles, streaming responses), domain navigation (PCs, NPCs, Locations, Lore, Hooks, Timeline, Inventory, DM-Notes)
2. **Entity Browsing & Detail** — brief summary + entity image + contextual inquiry scoped to the entity (e.g., "talk to" an NPC about shared history, character-scoped, no DM secrets revealed)
3. **Location Hierarchy** — drill-down navigation: region > city > district > building
4. **Playing Characters** — consistent first-level PCs with browsable profiles

### Key Design Principles
1. **Knowledge feels alive** — entity pages are dynamic summaries that update with each session, not static wiki entries
2. **Conversation is the interface** — inquiry chat is the primary interaction, not forms or search
3. **Character-scoped everything** — players never see what they shouldn't; every feature respects visibility
4. **Zero manual data entry** — fed by ingestion pipeline; DMs curate, not create from scratch
5. **Immersive** — character images, conversational bubbles, entity portraits; campaign companion, not database

### What the User App SPA Must Surface
From the master PRD, the user app needs UI for: entity pages (FR40-47), DM campaign view (FR48-60), player campaign view (FR61-67), chat/inquiry (FR68-72), billing management (FR73-83), user settings (FR84-90), ingestion review workflow (FR97-103), entity management (FR104-108), campaign management (FR109-116), notifications display, and sign-up/onboarding flows (FR27-39).

---

## 4. Domain Model

### 8 Domains (Lens-Owning)

| Domain | Lens | Description |
|--------|------|-------------|
| **PCs** | pc | Player characters — backstory, development, combat, social, quotes, goals, relationships |
| **NPCs** | npc | Named individuals the party interacts with — appearance, dialogue, status, relationships |
| **Locations** | location | Places and everything physically tied to them — geography, features, events, threats |
| **Lore** | lore | World-building — civilizations, history, religions, magic systems |
| **Hooks** | hook | Plot arcs — overarches and subarches, introduction to resolution |
| **Timeline** | timeline | Game calendar — day tracking, travel log, story events |
| **Inventory** | inventory | Party equipment, notable items, resource pools, transactions |
| **DM-Notes** | dm-secrets | DM-only knowledge — unrevealed plot, hidden backstory, mechanical secrets |

PC-Moments is deprecated (content now goes under PCs). Two cross-cutting lenses exist (knowledge-boundary, party-status) that run in phase 2 of ingestion.

### Entity Types
FR46 defines: NPCs, Locations, Lore, Hooks, Timeline Events, Inventory, PCs, DM Notes, PC Moments.

### Graph Schema (Neo4j)
- **Node types:** Entity, Domain, Evidence, Fact, Chunk
- **Structural edges:** HAS_FACT, FROM_SOURCE, CATEGORIZED_AS, KNOWN_BY, SUPERSEDES, DERIVED_FROM, HAS_CHUNK, CONTESTS
- **Semantic edges (within-domain only):** contains, connects_to, allied_with, hostile_to, member_of, originated_from
- Cross-domain discovery uses keywords in entity descriptions, not relationship edges
- Constraints: entity name uniqueness, GUID uniqueness per node type
- Full-text search indexes on entity (name, description) and fact (fact text) with standard-folding analyzer

### Knowledge Holders
- **Party** — all PCs collectively (for KNOWN_BY edges)
- **DM** — omniscient knowledge holder

### Visibility Model
- Facts have DM-secret visibility with a reveal lifecycle
- Content type determines default visibility: lore/campaign details = party-visible, DM notes = DM-only, backstories = player + DM, session transcripts = party-visible
- DM can override visibility on individual artifacts and facts
- No facts enter the queryable knowledge base without DM approval (FR102)

### Hierarchy
- Locations support depth: region > city > district > building
- Hooks support containment: overarches > subarches
- Timeline supports containment: timeline > events

---

## 5. Technical Constraints

### Backend (Existing — dndmaster-brainmap-apps)
- **Language:** C# / .NET 10
- **API:** ASP.NET Core REST API (port 8080, Docker)
- **Database:** Neo4j 5 Community — campaign-per-database isolation
- **Message Queue:** RabbitMQ 3 (fanout exchange for ingestion, per-lens queues)
- **Cache:** Redis 7 (inquiry session TTL, ingestion orchestration)
- **MCP Server:** Python (FastAPI/Starlette) — bridges Neo4j for tool access
- **LLM:** Claude primary (Opus for hard lenses, Sonnet for structured lenses, Haiku for utility), OpenAI secondary
- **Auth:** JWT-based (issuer: DndMaster, secret configured via env)
- **Containerization:** Docker Compose with profiles (ingestion, inquiry, gpt-test, mcp-client)

### Ingestion Pipeline
- 11 lens workers (9 domain + 2 cross-cutting), each in its own container
- Orchestrator pops jobs from Redis, publishes to per-lens RabbitMQ queues
- Configurable concurrency (INGESTION_LENS_CONCURRENCY, default 3)
- Phase 1 (domain lenses) runs in parallel; phase 2 (cross-cutting) runs after phase 1 completes
- Batch API support (INGESTION__UseBatchApi flag)

### Pre-computed Content
- FR45: All browsable content pre-computed and cached at ingestion time — no LLM calls on page load
- Entity write-ups regenerated when new evidence is ingested (FR41)

### Real-time Streaming
- Inquiry responses stream via the backend (inquiry worker with conversation TTL)
- Ingestion progress updates delivered to the user (implementation approach TBD)

### Frontend (To Be Built)
- Stack: TBD — to be decided during architecture/UX phase
- Type: SPA (Single Page Application)
- Must be separate from marketing site and admin dashboard
- Real-time capabilities required for inquiry streaming and ingestion progress

### Infrastructure Cost Reality
- Per-session extraction: ~$14-23 (batch API)
- Break-even: ~300-500 campaigns
- Gross margins: 20-50% depending on optimization
- Batch API is the single highest-impact cost optimization (50% savings)

---

## 6. Extended Player Tooling

From the app-vision document — NEW SCOPE not in the master PRD:

| Feature | Description |
|---------|-------------|
| **Character optimization guidance** | "How can I build more damage?" "What capabilities should I add at my next level?" Informed by character class, level, play style, party composition |
| **Roleplay coaching** | "How would my character react to this situation?" "What are my character's core motivations?" Helps players stay in character and deepen roleplay |
| **Combat effectiveness analysis** | Analysis of combat patterns from transcripts. "You tend to use [spell] a lot but [other spell] would have been more effective in [situation]" |
| **Party synergy** | How the player's character fits into party dynamic. Suggestions for complementary tactics |
| **Character development arcs** | Tracking how the character has grown over sessions, unresolved personal plot hooks, relationship evolution |

The prd-future-considerations doc also mentions:
- Player coaching — play style guidance, character optimization
- Character build assistance — leveraging knowledge of character, player tendencies, campaign context
- Player engagement analysis — surface disengagement signals, recommend actions
- Player self-improvement tools
- Player messaging system — session scheduling surveys, availability management, reminders
- Timeline view — chronological event navigation
- Campaign-level "story so far" summary for new players or observers

---

## 7. Extended DM Tooling

From the app-vision document — NEW SCOPE not in the master PRD:

| Feature | Description |
|---------|-------------|
| **Session builder** | AI-assisted session planning. "Build a session around the unresolved hook with the Red Circlet." Pulls relevant NPCs, locations, plot threads |
| **World crafting** | Generate new locations, NPCs, factions, lore consistent with existing campaign knowledge |
| **Future NPC name bank** | DMs pre-store names for future NPCs so canonical mappings are already in place when they appear in transcripts |
| **Encounter design** | Build encounters tuned to party's level, composition, and play style |
| **NPC workshop** | Flesh out NPC backstories, motivations, and secrets before they appear in-game |
| **Plot thread tracker** | Visual overview of all active, dormant, and resolved hooks with dependency mapping |
| **Session recap editing** | DM can review and tweak auto-generated recaps before they're visible to players |

The prd-future-considerations doc also adds:
- DM coaching — grounded in campaign data, help with craft improvement
- "Plan your next session" — structured session prep workflow from DM landing
- Difficult situation coaching — help DMs navigate interpersonal situations with players
- DM session notes generator
- Player behavior simulation

The master PRD's Phase 5 scope already planned: session prep assistant (E1), NPC/creature workshop (E2), DM craft coaching (E3), encounter design (E4), player behavior simulation (E5), DM session notes generator (E6). The app-vision document elevates and refines some of these into the web app PRD scope.

---

## 8. Competitive Landscape

### Direct AI Competitors (Transcript > Knowledge)

| Competitor | Price | What They Do | Key Gap vs DndMaster |
|------------|-------|-------------|---------------------|
| **Archivist** | $10-60/mo | Audio > transcription > recaps + chatbot. Discord bot. Public REST API. Foundry VTT integration. | Flat RAG over summaries — no graph, no provenance, no visibility filtering. Closest competitor; fast-follower threat |
| **SessionKeeper** | $4-25/mo | Audio > speaker ID > flat wiki | No graph, no DM-secret layer, pricing complaints |
| **GM Assistant** | ~$9/mo | Audio > notes. Solo founder | Key features "upcoming", not shipped |
| **Loreify** | Paid (unpublished) | Audio > structured notes. ~250 users | Notes only, no persistent KB, unproven PMF |
| **LoreKeeper.ai** | Unknown | Markets "deep lore insights" | Appears flat transcript storage underneath |
| **Saga20** | Unknown | Auto-wiki, Campaign Graph feature. Supports 5 systems | Can't share summaries with players. Multi-system is a competitive pressure point |

### Traditional Manual Tools

| Competitor | Price | Key Gap |
|------------|-------|---------|
| **World Anvil** | $7+/mo | 100% manual, explicitly anti-AI, "overwhelming" UI, feature bloat. Large frustrated user base |
| **Kanka** | Free/$5+/mo | Manual wiki, generous free tier creates pricing pressure |
| **LegendKeeper** | $9/mo | Manual wiki + maps, no AI |
| **D&D Beyond** | Varies | 13M+ accounts; could bundle AI notes at near-zero marginal cost. Platform risk |

### DndMaster Whitespace (No Competitor Has All)
1. Graph-native entity storage with typed relationships
2. Evidence provenance per fact (source chunk level)
3. DM-secret visibility filtering with reveal lifecycle
4. Temporal supersession (active > superseded fact lifecycle)
5. Cross-session entity continuity at fact level (not summary level)
6. Source text stored alongside derived facts for verification
7. Zero manual data entry — automated ingestion is the default path

### Competitive Pressures Noted
- Saga20 already supports 5 systems; LoreKeeper.ai supports 6 — multi-system expansion has urgency
- Archivist has shipped a public REST API and Foundry VTT integration — ecosystem moat forming
- D&D Beyond character import is a potential onboarding hook (no competitor has it)
- Foundry VTT integration is the highest-priority integration gap

---

## 9. Open Questions

### Scoping Questions for This PRD
1. **Which extended player/DM tooling features are in-scope for the web app MVP vs. deferred?** The app-vision introduces them as new scope, but the master PRD defers most to Phase 5. Should the web app PRD include any of these at launch?
2. **Is session recap editing (DM reviews before player visibility) in the initial web app scope?** The app-vision lists it; the master PRD does not explicitly include it as a separate FR.
3. **NPC name bank — is this an MVP feature or deferred?** It reduces the canonical approval queue but adds a new management surface.
4. **What level of entity image support is expected?** The app-vision mentions generated images, template/placeholder images, and character image backdrops in the chat. The prd-future-considerations doc has detailed AI image generation features as future candidates.
5. **Plot thread tracker — visual or list-based for initial scope?** The app-vision describes a "visual overview with dependency mapping" which is a significant UI investment.

### Technical Questions
6. **Frontend stack decision** — React/Next.js, Vue/Nuxt, or other? The tech-stack doc says TBD. Clerk recommendation implies React/Next.js.
7. **Real-time implementation** — WebSockets, SSE, or polling for inquiry streaming and ingestion progress? The master PRD says "implementation approach decided at architecture phase."
8. **How does the SPA authenticate against the C#/.NET API?** JWT is configured but the auth provider (Clerk recommended in technical strategy) needs to integrate with the existing JWT setup.
9. **Campaign-per-database vs. shared database with campaign scoping** — the technical strategy research recommends reconsidering the PRD's DB-per-campaign model for operational simplicity.

### Business Questions
10. **Player pricing: $5 or $10/mo?** Still open per the product brief.
11. **Observer role behavior** — the master PRD mentions Observer with read-only party-level visibility, but FRs don't detail it. Is it in-scope?
12. **Co-DM role** — the prd-future-considerations mentions it. In-scope or deferred?
13. **Free/cheap tier possibility** — the prd-future-considerations mentions a flat RAG free tier as an on-ramp. Does this affect the web app PRD?

### Unresolved from Prior Documents
14. **Unit economics** — per-session cost ($14-23 batch) vs. per-campaign revenue ($25-40/mo) is tight. How does this constrain feature scope (e.g., extended tooling = more LLM calls)?
15. **Mobile experience** — FR F8 specifies mobile-friendly (responsive web). How much UX investment for the mobile path?
16. **Onboarding flow** — DM narration backfill path (zero-doc onboarding, validated by Leonard) is in prd-future-considerations. Is it in this PRD's scope?
