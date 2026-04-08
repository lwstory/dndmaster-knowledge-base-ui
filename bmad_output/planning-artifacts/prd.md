---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-02b-vision', 'step-02c-executive-summary', 'step-03-success', 'step-04-journeys', 'step-05-domain', 'step-06-innovation', 'step-07-project-type', 'step-08-scoping', 'step-09-functional', 'step-10-nonfunctional', 'step-11-polish', 'step-12-complete']
classification:
  projectType: 'SaaS B2C (Web Application)'
  domain: 'Entertainment / TTRPG'
  complexity: 'Medium'
  projectContext: 'Brownfield'
inputDocuments:
  - 'bmad_output/reference-materials/knowledge-brief.md'
  - 'bmad_output/planning-artifacts/app-vision.md'
  - 'bmad_output/reference-materials/product-brief.md'
  - 'bmad_output/reference-materials/product-brief-DndMaster-distillate.md'
  - 'bmad_output/reference-materials/master-prd.md'
  - 'bmad_output/reference-materials/technical-strategy-research.md'
  - 'bmad_output/reference-materials/prd-future-considerations.md'
  - 'bmad_output/reference-materials/brainstorming-session-2026-03-26-001.md'
  - 'bmad_output/reference-materials/brainmap-index.md'
  - 'bmad_output/reference-materials/legends-campaign-index.md'
  - 'docs/hitl-self-healing.md'
documentCounts:
  briefs: 3
  research: 1
  brainstorming: 1
  projectDocs: 4
  visionDocs: 1
  futureConsiderations: 1
workflowType: 'prd'
---

# Product Requirements Document - DndMaster Web Application

**Author:** Leonard
**Date:** 2026-04-07

## Executive Summary

The DndMaster Web Application is the paid user-facing SPA where DMs and players interact with their campaign knowledge base. It is one of three separate SPAs in the DndMaster product (alongside the marketing site and admin dashboard) and sits atop an existing C#/.NET backend with Neo4j graph storage, RabbitMQ message queues, and a multi-lens AI extraction pipeline already validated across two live campaigns.

This PRD defines the user application — the product users pay for. DMs upload session transcripts and campaign artifacts through capture plugins and file upload; the backend extraction pipeline structures everything into a living knowledge graph. The web application surfaces that graph through conversational inquiry, dynamic entity pages, domain browsing, DM curation tools, and player-scoped views. It also defines two new capability areas not covered by the master PRD: extended player tooling (character optimization, roleplay coaching, combat analysis, party synergy, development arcs) and extended DM tooling (session builder, world crafting, NPC name bank, encounter design, NPC workshop, plot thread tracker, session recap editing).

The core user experience centers on three interactions: (1) a campaign landing page with the last session recap front-and-center and an inquiry chat panel with character image backdrop and conversational bubbles; (2) entity browsing with narrative write-ups, entity portraits, and contextual inquiry scoped to each entity; and (3) domain navigation across PCs, NPCs, Locations, Lore, Hooks, Timeline, Inventory, and DM-Notes.

**Target users:** DMs (campaign owners, primary buyers — $20/mo base) and players (join via DM invite, character-scoped access — $5-10/mo). No free tier. Per-campaign billing with DM cost decreasing as players join.

### What Makes This Special

1. **Conversation is the interface.** The primary interaction is natural language inquiry — users "talk to" their campaign through a chat interface with streaming responses, character image backdrops, and conversational bubbles. This is not a search box on a wiki; it is a campaign companion that responds in character-scoped context.

2. **Knowledge feels alive.** Entity pages are dynamic narrative summaries regenerated automatically when new evidence is ingested. They are not static wiki entries maintained by hand. Every entity page includes a contextual inquiry window scoped to that entity — players can "talk to" an NPC about shared history, filtered to what their character actually knows.

3. **Character-scoped everything.** Fact-level visibility filtering with a DM-secret reveal lifecycle is fundamental to the UX, not a permission layer bolted on after the fact. The DM sees everything; players see only what their characters know. This is the capability that makes the platform safely shareable with players — no competitor has it.

4. **Zero manual data entry.** The app is fed entirely by the automated ingestion pipeline. DMs curate (approve canonical names, correct facts, adjust visibility) but never create knowledge from scratch. The system gets more accurate with every session as the canonical dictionary grows.

5. **Immersive design.** Character images as chat backdrops, entity portraits, dark fantasy theme, conversational bubbles — the application should feel like a campaign companion, not a database admin tool.

6. **Contextual entity inquiry is a roleplay experience.** On every entity page, a focused chat window is scoped to that entity. Players can "talk to" NPCs about shared history — "Why did you want to hang the party in Carnegie Mellon?" — and the system responds from the character's perspective in a cheeky, roleplay-flavored way, drawing on transcript evidence, without revealing DM secrets. This is not generic inquiry on an entity page; it is a distinctive, immersive interaction that makes entities feel like living characters.

### Core Interaction Principles

**Session recaps are the entry point.** The last session executive summary is front-and-center on every campaign landing page load — before entity browsing, before inquiry, before anything else. Recaps are the "previously on..." moment that grounds the user in the campaign. They are the hook that keeps both DMs and players returning between sessions.

**DMs curate, they don't create from scratch.** The DM's primary interaction patterns are review/approve/correct/override — not create/write/fill-in-forms. The DM workflow UX is built around curation surfaces: canonical name approval queue, fact review queue, visibility toggles, recap editing. The only creation-oriented workflows are the extended DM tooling (session builder, world crafting, NPC workshop), and even there the AI generates content and the DM refines it. This curation-first model is a key differentiator from World Anvil/Kanka where DMs build everything from blank pages.

**Key actions reachable in 1-2 clicks from landing.** Social media research found: "It has to be something I can do with like two clicks, or I'll never use it." Inquiry, entity browsing, and recap reading must be reachable in 1-2 taps/clicks from the campaign landing page.

## Project Classification

| Dimension | Value |
|-----------|-------|
| **Project Type** | SaaS B2C (Web Application — Single Page Application) |
| **Domain** | Entertainment / TTRPG |
| **Complexity** | Medium — technically sophisticated (graph DB, multi-lens AI, real-time streaming, visibility filtering) but no regulatory compliance beyond standard PCI (via Stripe), COPPA age gating, and GDPR |
| **Project Context** | Greenfield SPA integrating with existing backend — the frontend is a blank canvas (no existing code, tech stack TBD) but heavily constrained by the existing C#/.NET REST API contract, Neo4j schema, JWT auth model, and RabbitMQ event model. The SPA conforms to the backend's data model and API surface; it does not inherit frontend tech debt. |

## Success Criteria

### User Success

**DM aha moment:** Query the knowledge base about a detail from sessions ago and get a cited, accurate answer in seconds — without digging through notes or transcripts. This should happen within the DM's first session with ingested content.

**Player aha moment:** Ask a question about their character's backstory or a historical campaign fact at the table on their phone and get an immediate, character-scoped answer — without interrupting the game or bothering the DM.

**Session recaps:** DM reads AI-generated session notes to the table as a recap. Players show up informed without anyone having taken notes. Recaps are available before the next session.

**DM curation feels lightweight:** Canonical name approval, fact review, and visibility adjustments require minimal effort per session. The system handles the heavy lifting; the DM stays in control with a few approvals per ingestion.

**Immersive experience:** Users describe the app as a campaign companion, not a tool. The conversational interface, character imagery, and entity portraits create engagement beyond utility.

### Business Success

| Metric | 3 Months | 6 Months | 12 Months |
|--------|----------|----------|-----------|
| Paying campaigns | 100 | 500 | 1,500 |
| Monthly cohort retention | — | >70% | >70% |
| Referral-sourced campaigns | — | — | >20% of new activations |
| Player adoption per campaign | — | >50% of table members | >60% of table members |

**Key segmentation:** Track retention separately for campaigns starting fresh vs. those backfilling existing artifacts — the value curve is different.

**Activation threshold:** Users who complete 5+ sessions retain at meaningfully higher rates. Track this as the activation signal.

**Engagement signals:** DM queries per week (active DMs query between sessions), player logins per session cycle, entity page views per campaign.

### Technical Success

| Metric | Target |
|--------|--------|
| Entity page load (pre-computed) | <1s (content is cached at ingestion time, no LLM calls on page load) |
| Inquiry first token latency | <500ms (streaming response) |
| Inquiry complete response | <10s for typical queries |
| SPA initial load | <3s on broadband, <5s on mobile 4G |
| Mobile responsiveness | Key flows usable on phone (inquiry, entity browsing, recaps) |
| Real-time ingestion progress | Updates visible within 5s of backend state change |
| Availability | 99.5% uptime (startup-appropriate, not over-engineered) |

### Measurable Outcomes

- Users who complete 5+ ingested sessions retain at meaningfully higher rates — validate this hypothesis and track as activation threshold
- DM queries per week as engagement signal — active DMs ask questions between sessions, target 3+ queries/week for engaged users
- Player adoption rate per campaign — percentage of table members who sign up after DM creates campaign, target >50% at 6 months
- Time from first upload to first meaningful inquiry — measure onboarding friction, target <30 minutes for a single transcript
- DM curation time per session — canonical approvals + fact review should be <15 minutes per ingested session

## Product Scope

See [Project Scoping and Phased Development](#project-scoping-and-phased-development) for full MVP feature set, Growth features, Vision features, and risk mitigation strategy.

**Summary:** MVP delivers 14 capability areas (onboarding, campaign landing, entity pages, inquiry, ingestion review, DM curation, session recaps with editing, plot thread tracker, entity/campaign management, billing, settings, notifications). Growth adds extended player/DM tooling. Vision adds visual campaign experience, AI images, and platform expansion.

## User Journeys

### Journey 1: Fresh-Start DM — First Campaign Setup

**Marcus**, a homebrew DM running a biweekly D&D campaign for 4 players. He has been DMing for 3 years and spends 4-6 hours per session prepping — most of it reconstructing what happened in previous sessions from scattered Google Docs and fading memory. He heard about DndMaster from a Reddit thread on r/DMAcademy.

**Opening:** Marcus lands on the marketing site, watches the 60-second demo, and clicks "Start Your Campaign." He creates an account — email, password, name, date of birth, privacy consent. Payment information is collected (Stripe). He selects "New Campaign" (vs. backfill), names it "The Obsidian Crown," and enters a brief campaign description.

**Rising Action:** The campaign landing page detects empty state — no evidence ingested yet — and displays a getting-started guide: (1) upload artifacts, (2) invite players, (3) set up capture. Marcus uploads his first session transcript. He watches ingestion progress in real-time as the pipeline processes the transcript through extraction. When complete, the system surfaces a queue of new proper nouns — character names, locations, factions. Marcus confirms canonical spellings for "Thalorien," "Grimwatch Keep," and "The Pale Covenant." He reviews the extracted facts, approves them, and the knowledge base goes live.

**Climax:** Marcus types his first inquiry: "What did the party promise the blacksmith in Grimwatch?" The system responds with a cited answer, referencing the specific transcript section. Marcus grins — this is information he would have had to dig through 30 pages of notes to find. He sends player invites via email.

**Resolution:** Over the next few sessions, Marcus uploads transcripts after each game. The canonical dictionary grows; name confirmations decrease. He reviews session recaps before they go live to players, tweaking a detail here and there. His prep time drops from 4 hours to under 1 hour — he now spends that time creating new content rather than reconstructing continuity. Between sessions, he checks the plot thread tracker to see which hooks are still active.

**Capabilities revealed:** Account creation, payment, campaign creation, onboarding guide, artifact upload, ingestion progress, canonical name approval, fact review, inquiry chat, player invites, session recap editing, plot thread tracker.

### Journey 2: Backfill DM — Importing a Legacy Campaign

**Sarah**, a DM with an 18-month campaign — 35 sessions of transcripts, lore documents, and handwritten notes scattered across OneNote, Google Drive, and a half-maintained wiki on World Anvil that her players never look at.

**Opening:** Sarah signs up, creates her campaign "Legends of Ashenmoor," and selects "Backfill existing campaign." The system explains the recommended ingestion order: world lore first, then backstories and DM content, then session transcripts.

**Rising Action:** Sarah uploads 8 lore documents and 4 character backstories. While those process, she continues uploading — 35 session transcripts in bulk. Ingestion runs over the course of several hours. Sarah receives progress notifications as batches complete. The canonical name queue is substantial — dozens of NPCs, locations, and factions accumulated over 18 months. She works through confirmations in batches, correcting "Thoradin" to "Thoradin Ironforge" and merging two entities that were actually the same NPC ("the old man" and "Devrone").

**Climax:** With ingestion complete, Sarah queries: "What happened to the artifact the party found in the Sunken Library?" The system traces across 12 sessions of evidence, showing when the artifact was found, who carried it, what they learned about it, and that a faction is currently searching for it. Sarah has never had this level of recall across her entire campaign history.

**Resolution:** Sarah installs the Discord capture bot for future sessions. New transcripts are automatically captured, and the canonical dictionary — now rich from the backfill — handles most name resolution automatically. Her players finally have a way to catch up on campaign history without reading a wiki. One player queries "what do I know about the Pale Covenant?" and gets a character-scoped answer — facts their character was present for, with DM secrets filtered out.

**Capabilities revealed:** Bulk artifact upload, batch ingestion progress, canonical approval queue, entity merge/split, evidence management, inquiry across deep history, Discord capture setup, player-scoped queries.

### Journey 3: Player — Joining and Using the Campaign

**Kai**, a player in Marcus's campaign. Kai plays Thalorien, an elven ranger. Kai gets texts before sessions asking "wait, who was that NPC?" and often shows up underprepared because reading Marcus's Google Doc notes is tedious.

**Opening:** Kai receives an email invite from Marcus. The invite specifies the campaign name and Kai's character assignment (Thalorien). Kai clicks the link, creates an account — email, password, name, DoB, privacy consent, payment. Kai lands on the campaign page, pre-linked to Thalorien.

**Rising Action:** Kai's landing page shows the most recent session recap — a narrative summary of last session's events. Below that is the inquiry chat with Thalorien's portrait as the backdrop. Kai browses the NPC domain and clicks on "Mayor Isabelle" — an entity page shows a brief narrative summary, her portrait, and a contextual inquiry window. Kai types: "Why did you want to hang the party in Carnegie Mellon?" The system responds in a cheeky character-aware style, drawing on transcript evidence, filtered to what Thalorien actually witnessed.

**Climax:** Mid-session at the table, the party encounters a faction they met 8 sessions ago. Kai pulls out their phone, opens the app, and queries "what do I know about the Pale Covenant?" In seconds, a character-scoped answer appears — Thalorien's direct experiences with this faction, but not the DM's secret notes about their true motivations. Kai roleplays accordingly, and Marcus doesn't have to pause the game to recap.

**Resolution:** Before each session, Kai reads the session recap on the app. Between sessions, Kai explores entity pages — reading about NPCs, locations, and plot hooks their character knows about. The inquiry chat becomes Kai's go-to for "wait, what happened with...?" questions. DM secrets stay hidden; Kai only sees what Thalorien would know.

**Capabilities revealed:** Email invite flow, account creation via invite, character assignment, player landing page, session recap reading, entity browsing (character-scoped), contextual entity inquiry, mobile responsiveness, DM-secret filtering.

### Journey 4: DM Session Prep — Curation and Planning

**Marcus** (returning), preparing for next week's session. He sits down at his desk between sessions.

**Opening:** Marcus opens the app and lands on his DM campaign view. The landing page shows the last session executive summary and a prominent badge: "3 pending actions" — canonical approvals from the latest ingestion, plus one fact flagged for review.

**Rising Action:** Marcus handles the pending actions first. He approves two new canonical names and edits one fact that was incorrectly attributed (the system extracted "Thalorien attacked the guard" when it was actually another PC). The correction supersedes the original with an audit trail. Next, Marcus opens the session recap from last session. He edits two sentences — softening a detail that was more dramatic than what actually happened — and publishes it for players.

**Climax:** Marcus opens the plot thread tracker. He sees active hooks: the Red Circlet mystery (introduced session 12, unresolved), the Pale Covenant's pursuit (introduced session 20, escalating), and a personal quest for Thalorien (introduced session 25). He decides to build next session around the Red Circlet. He opens inquiry and asks: "What does the party know about the Red Circlet? Who have they talked to about it?" The system provides a comprehensive, cited answer spanning multiple sessions.

**Resolution:** Armed with the inquiry output, Marcus plans his session in under an hour. He toggles DM-only visibility on a few new facts he is injecting — secrets about the Red Circlet that will be revealed next session. When the session happens and those facts are revealed, the visibility will update automatically.

**Capabilities revealed:** DM landing page, pending tasks, canonical name management, fact correction (supersession), session recap editing, plot thread tracker, inquiry for session prep, DM fact injection, visibility management, DM-only content.

### Journey Requirements Summary

| Journey | Key Capabilities |
|---------|-----------------|
| **Fresh-Start DM** | Account creation, payment, campaign creation, onboarding guide, artifact upload, ingestion progress, canonical name approval, fact review/approval, inquiry chat, player invites, session recap editing, plot thread tracker |
| **Backfill DM** | Bulk artifact upload, batch ingestion progress, canonical approval queue (bulk), entity merge/split, evidence management, deep history inquiry, capture plugin setup |
| **Player** | Email invite flow, account creation via invite, character assignment, player landing (character-scoped), session recap reading, entity browsing (scoped), contextual entity inquiry, mobile responsiveness, DM-secret filtering |
| **DM Session Prep** | DM landing with pending tasks, canonical name management, fact correction with audit trail, session recap editing, plot thread tracker, inquiry for prep, DM fact injection, visibility toggle, DM-only content denoting |

### Research Items

- **Campaign dissolution factors** — research what causes D&D groups to disband, to inform retention strategy and identify preventable churn triggers
- **Session scheduling** — potential quick win: automated scheduler for session planning and numbering

## Core DM Workflows

These three workflows are the trust engine of DndMaster. They transform raw AI extraction into a curated, trustworthy knowledge base. The UX must make these feel lightweight — curation, not chores.

### Upload Workflow

**Flow:** DM selects files (drag-and-drop or file picker, multi-file) -> selects content category per file (lore, transcript, backstory, DM notes, campaign details) -> confirms/edits artifact names -> assigns origin date -> assigns session number (for transcripts) -> submits for ingestion.

**Queue management:** DM sees a persistent upload/ingestion status panel showing artifacts in states: queued, processing, complete, failed. Real-time progress updates per artifact. Clear error messaging for failures with retry option. Email notification when processing completes.

**New campaign guidance:** For new campaigns with no ingested content, the system recommends ingestion ordering: world lore and campaign setting first, then character backstories and DM preparatory content, then session transcripts in chronological order. This order gives the extraction pipeline maximum context for entity resolution.

### Canonical Name Approval Workflow

**Flow:** After extraction surfaces new proper nouns -> DM sees a queue of pending canonical names on the landing page (badge/count) -> for each name, DM can: confirm the spelling as-is, correct the spelling (e.g., "Carnegie Melon" -> "Carnegie Mellon"), link it as an alias to an existing entity, or dismiss it.

**Entity alias management:** DM can link multiple name variants to a single canonical entity. "Mal", "Maleavictus", and "Maleavictus Kane" all resolve to one entity. When entities are merged, all associated facts and relationships are updated automatically. When an entity is incorrectly merged, the DM can split it back into separate entities.

**This must feel lightweight:** The canonical approval queue is the most frequent DM interaction after initial ingestion. Over time, the campaign dictionary grows and fewer names need approval. The UX should support rapid batch approval — confirm many names quickly, correct the exceptions.

### DM Fact Correction and Injection Workflow

**Fact correction flow:** DM spots an incorrect fact (e.g., "Thalorien attacked the guard" when it was actually another PC) -> DM edits the fact -> the corrected fact supersedes the original with a full audit trail -> the original is preserved as superseded, not deleted -> all downstream surfaces (entity pages, inquiry responses) reflect the correction.

**Fact injection flow:** DM adds an authoritative fact directly ("the DM said so" as a first-class evidence source) -> the injected fact enters the knowledge base with DM attribution -> can be used in inquiry responses and entity pages.

**Visibility management:** DM can toggle visibility on individual facts (party-visible, DM-only) at any time. DM can reveal previously hidden facts when they are disclosed in-session. DM-only material is visually denoted throughout all views so the DM always knows what players can and cannot see.

**Provenance:** DM can view any fact's provenance chain — click from the fact to the original source text, see which evidence source and chunk it was derived from. This enables accurate corrections because the DM can verify what the AI extracted against the raw source material.

## Domain-Specific Requirements

The Entertainment/TTRPG domain has no heavy regulatory burden comparable to healthcare or fintech. The complexity here is technical (graph DB, multi-lens AI, visibility filtering) rather than compliance-driven. The following domain-specific constraints apply:

- **Payment processing:** PCI DSS compliance via Stripe — never handle raw card data. The web app integrates with Stripe's hosted checkout and customer portal. No custom payment forms.
- **User privacy / PII:** Account data (email, name), campaign content (transcripts contain real conversations, personal jokes, off-topic discussion, real voices). Requires privacy policy, data retention policy, and GDPR compliance if serving EU users (right to deletion, data export on request). Campaign data is owned by the DM — DM deletes campaign, players lose access.
- **Children's privacy:** TTRPG players can be minors. COPPA considerations if under-13 users are possible. Age gating required during account creation (FR28-29).
- **Campaign data sensitivity:** Transcripts are recordings of real people's conversations. Data isolation between campaigns is architectural (campaign-per-database in Neo4j). The web app must never leak data across campaign boundaries.
- **DM-secret visibility integrity:** A player seeing DM-only content is a campaign-spoiling, trust-destroying event. The visibility model is a security boundary, not a UI preference. The web app must enforce visibility filtering at the API response level, not merely hide content client-side.
- **Content policy:** User-generated content disclaimer — DndMaster stores and processes but does not moderate campaign content. No content filtering on campaign data (campaigns contain fictional violence, mature themes, etc.).
- **LLM output trust:** Inquiry responses must be grounded in campaign evidence with citations. Hallucinated content erodes trust instantly. The web app should display source evidence links alongside inquiry answers.

## Innovation

### Detected Innovation Areas

1. **Multi-lens AI extraction into a knowledge graph** — not summarization, not RAG over flat documents, not a wiki. Domain-specific AI agents produce structured, linked, provenance-tracked facts with temporal lifecycle and visibility filtering. No competitor does this. The closest (Archivist) runs flat RAG over session summaries.

2. **Fact-level visibility filtering with reveal lifecycle** — DM-secret access control at the individual fact level, with an in-game lifecycle (secret, partially revealed, fully revealed). This is what makes the platform safely shareable with players. No competitor has it. Without it, DMs will never give players access to campaign knowledge tools.

3. **Conversation as the primary interface** — the web app innovation is that inquiry chat (not search, not navigation, not forms) is the default interaction. Users "talk to" their campaign. Contextual inquiry scoped to individual entities (e.g., "talk to" an NPC about shared history) is a novel interaction pattern for knowledge base tools.

4. **Campaign-specific vocabulary that improves over time** — the canonical name dictionary is a compounding accuracy advantage. Each DM correction teaches the system. Cross-campaign patterns (common D&D entities, fantasy tropes) further improve extraction for new campaigns.

### Validation

The core innovation is already validated:
- PoC tested across 2 live campaigns, 60+ evidence sources, 1,614 facts, 318 entities, 2,900 provenance links
- Extraction benchmark: 59 questions against 2,366 facts — Sonnet: 50/57 complete with 0 wrong; Opus: 47/57 complete with 1 wrong. Near-zero hallucination rate.
- The web app UX (conversational interface, immersive design, contextual entity inquiry) is not yet validated — this is the primary innovation risk for this PRD.

### Competitive Whitespace

No competitor combines all of these:
1. Graph-native entity storage with typed relationships
2. Evidence provenance per fact (source chunk level)
3. DM-secret visibility filtering with reveal lifecycle
4. Temporal supersession (active/superseded fact lifecycle)
5. Cross-session entity continuity at fact level (not summary level)
6. Source text stored alongside derived facts for verification
7. Zero manual data entry — automated ingestion is the default path

### Risk Mitigation

| Innovation Risk | Mitigation |
|----------------|------------|
| Conversational UI feels gimmicky vs. traditional navigation | Dual interface: inquiry chat AND traditional entity browsing. Users choose their preferred interaction mode. |
| Immersive design slows development without adding value | Start with clean, functional UI. Layer immersive elements (character backdrops, portraits) iteratively based on user feedback. |
| Extended tooling features generate excessive LLM costs | Design extended tools to leverage existing graph data rather than making fresh LLM calls. Character optimization, combat analysis, and party synergy can be derived from stored facts. |
| Character-scoped inquiry reveals DM secrets via inference | Server-side visibility enforcement. The API never returns DM-secret facts to player requests. Client-side filtering alone is insufficient. |

## Web Application Requirements

### Architecture

- **Type:** Single Page Application (SPA) — not MPA, not SSR-rendered. Client-side routing with API-driven data fetching.
- **Deployment:** Three separate SPAs — marketing site, user application (this PRD), and admin dashboard. Each independently deployable.
- **Backend integration:** REST API (C#/.NET on port 8080, Docker). The SPA consumes the existing API; it does not include server-side rendering or its own backend.
- **Frontend stack:** TBD — to be decided during architecture phase. Requirements that constrain the choice: real-time streaming support, rich interactive UI (entity browsing, chat interface, conversational bubbles), responsive design, integration with auth provider (JWT-based), integration with payment provider (Stripe).
- **Auth:** JWT-based authentication with an auth provider integration (e.g., Clerk). The backend already has JWT verification configured (issuer: DndMaster, secret via env). The SPA must handle token acquisition, refresh, and inclusion in API requests.
- **Real-time:** Required for inquiry response streaming and ingestion progress updates. Implementation approach (WebSockets, SSE, or polling) decided at architecture phase. SSE is the likely fit for streaming LLM responses; WebSockets or polling for ingestion progress.

### Browser Support

| Browser | Minimum Version | Priority |
|---------|----------------|----------|
| Chrome | Latest 2 major versions | Primary |
| Firefox | Latest 2 major versions | Primary |
| Safari | Latest 2 major versions (macOS + iOS) | Primary (mobile players use Safari) |
| Edge | Latest 2 major versions | Secondary |

No IE11 support. No legacy browser support. Target modern evergreen browsers.

### Responsive Design

Mobile responsiveness is required — not a separate mobile app, but responsive web design that works on phone screens. Key flows that must work on mobile:

| Flow | Mobile Priority | Notes |
|------|----------------|-------|
| Inquiry chat | Critical | Players use this at the table on phones |
| Entity browsing | Critical | Quick lookup during sessions |
| Session recaps | Critical | Read between sessions on phone |
| Domain navigation | High | Browse NPCs, locations, etc. |
| DM campaign landing | Medium | DMs primarily use desktop for prep |
| Ingestion review / fact approval | Low | DM desktop workflow |
| Billing management | Low | Infrequent, desktop-appropriate |
| Entity management (merge/split) | Low | Complex DM workflow, desktop |

Design for desktop-first with mobile breakpoints. The inquiry chat and entity browsing must be fully functional at 375px width (iPhone SE).

### Performance Targets

| Metric | Target | Rationale |
|--------|--------|-----------|
| First Contentful Paint | <1.5s | Standard web performance |
| Largest Contentful Paint | <2.5s | Core Web Vitals threshold |
| Time to Interactive | <3s on broadband, <5s on 4G | Players at table need fast load |
| Entity page render | <1s | Content is pre-computed and cached server-side at ingestion time (FR45) |
| Inquiry first token | <500ms | Streaming response should start quickly |
| Bundle size (initial) | <300KB gzipped | Mobile data budget |
| Route transitions | <200ms | SPA navigation should feel instant |

### SEO

SEO is not needed for the user application SPA. The marketing site (separate SPA) handles SEO. The user app is behind authentication — no public pages to index.

### Accessibility

WCAG 2.1 AA compliance target. Key considerations:
- Chat interface must be keyboard-navigable and screen-reader compatible
- Entity pages must have proper heading hierarchy and alt text for images
- Color contrast ratios must meet AA standards (4.5:1 for text)
- Focus management for SPA route transitions
- Streaming inquiry responses must be announced to assistive technology

### Tenant Model

Database per campaign — clean isolation, independent lifecycle, easy to archive/delete. The backend handles this; the SPA uses campaign-scoped API endpoints. The SPA must never make cross-campaign data requests. Campaign context is established at login/selection and maintained throughout the session.

### Roles

| Role | Access Level | Description |
|------|-------------|-------------|
| **DM** | Full | Campaign owner. Uploads, ingests, curates, manages, sees all (including DM secrets) |
| **Player** | Character-scoped | Invited by DM. Queries, browses, reads recaps — filtered to character knowledge |

Owner is a billing attribution on the DM role, not a separate role. Observer and Co-DM roles are deferred (not in this PRD).

### Security

| Concern | Requirement |
|---------|------------|
| Authentication | JWT tokens via auth provider. Secure token storage (httpOnly cookies or secure storage). Token refresh flow. |
| Authorization | API enforces role-based access. SPA never relies on client-side role checks alone. |
| Visibility enforcement | DM-secret filtering happens server-side. The API never returns DM-only facts to player requests. The SPA does not perform visibility filtering — it trusts the API response. |
| XSS prevention | Sanitize all rendered content, especially inquiry responses and entity write-ups that contain LLM-generated text. |
| CSRF protection | Standard CSRF tokens or SameSite cookie configuration. |
| File upload | Malware scanning, file type validation (magic bytes), size limits — handled by backend but SPA enforces client-side validation for UX. |
| Rate limiting | API rate limits per user per hour/day. SPA displays appropriate messaging when rate limited. |

## Project Scoping and Phased Development

### MVP Strategy

**Approach:** Problem-solving MVP — prove that automated ingestion into a queryable knowledge base, surfaced through an immersive web app, delivers value that manual note-taking, scattered documents, and flat AI summaries cannot. The PoC validates the core pipeline; the MVP productionizes the user-facing experience.

**Core premise:** The web app MVP must support the four user journeys defined above: Fresh-Start DM, Backfill DM, Player, and DM Session Prep. If any of these journeys is broken, the product fails.

**Resource requirements:** Two technical co-founders. Target: MVP in 1-2 months (3 months worst case). Backend exists; the MVP scope is the frontend SPA, API integration, auth, and billing.

### MVP Feature Set (Phase 1)

**Core user journeys supported:** All four (Fresh-Start DM, Backfill DM, Player, DM Session Prep).

**Must-have capabilities:**

| Capability Area | MVP Scope | Rationale |
|----------------|-----------|-----------|
| DM Onboarding | Account creation, payment, campaign creation, getting-started guide | Without this, no users enter the system |
| Player Onboarding | Email invite, account creation, character assignment | Without this, no players join |
| Campaign Landing | Last session recap, inquiry chat panel, domain navigation | Core experience — first thing users see |
| Entity Pages | Narrative write-ups, entity portraits (placeholder/uploaded), contextual inquiry | Core knowledge browsing experience |
| Domain Browsing | 8 domains, location hierarchy, entity search | Navigation backbone |
| Inquiry Chat | NL questions, streaming responses, evidence citations, persistent history | Primary interaction — "conversation is the interface" |
| Ingestion Review | Session numbering, visibility defaults, DM approval gate, fact review | DM curation workflow — no facts without approval |
| Entity Management | Browse, edit names/aliases, merge, split | DM data quality control |
| Campaign Management | Create, archive, delete, assign characters/roles, member management | Multi-campaign, multi-user support |
| Session Recap Editing | DM reviews/edits recaps before player visibility | PO decision: MVP scope |
| Billing | Subscription management, payment methods, campaign activation | Revenue from day one |
| User Settings | Profile, notifications, privacy, speaker config | Basic account management |
| Notifications | Display pending actions, ingestion status, recap availability | Keep users informed |
| Plot Thread Tracker | List-based view of active/dormant/resolved hooks | Lightweight DM prep tool |

**Explicitly NOT in MVP:**
- Extended player tooling (character optimization, roleplay coaching, combat analysis, party synergy, development arcs) — Growth phase
- Extended DM tooling (session builder, world crafting, NPC name bank, encounter design, NPC workshop) — Growth phase
- Visual plot thread tracker (dependency mapping, visual overview) — Growth phase
- Interactive visual entity graph — Vision phase
- Campaign timeline visualization — Vision phase
- AI-generated entity images — Vision phase
- Observer role, Co-DM role — Deferred
- Free tier — Rejected (no free tier by PO decision)
- Narration backfill onboarding — Deferred

### Post-MVP Features

**Phase 2 — Growth (Extended Tooling):**

All extended player and DM tooling features. These are fully specified in the Functional Requirements section of this PRD but scoped for post-MVP delivery. Design decisions:
- Extended tooling should minimize additional LLM calls where possible — leverage existing graph data (stored facts, entity relationships, combat data from transcripts) rather than making fresh extraction calls for each feature use
- Extended tooling features should be accessible from a dedicated "Tools" section in the navigation, separate from core knowledge browsing
- Each tool should have a clear entry point and self-contained workflow

**Phase 3 — Vision (Visual and Platform):**

Visual campaign experience (entity graph, timeline, NPC network), AI-generated images, player messaging, system-agnostic expansion. These require significant additional infrastructure and are not constrained by the web app PRD.

### Risk Mitigation Strategy

**Technical Risks:**

| Risk | Severity | Mitigation |
|------|----------|------------|
| Real-time streaming complexity | Medium | Start with SSE for inquiry streaming (simplest). Defer WebSocket for interactive features. Use polling as fallback for ingestion progress. |
| Frontend performance with large campaigns | Medium | Pre-computed entity content (FR45) avoids LLM calls on page load. Paginate entity lists. Lazy-load domain sections. |
| Auth provider integration with existing JWT | Low | The backend JWT setup is straightforward. Auth provider must issue JWTs compatible with the existing verification. |
| Immersive design scope creep | Medium | Ship functional UI first. Add character backdrops, conversational bubbles, dark theme as iterative polish — not blocking MVP launch. |

**Market Risks:**

| Risk | Severity | Mitigation |
|------|----------|------------|
| Player adoption too low | High | The DM is the buyer; player value is a retention multiplier, not the core sale. Track player adoption per campaign but don't gate MVP launch on it. |
| Retention cliff before 5 sessions | High | Optimize onboarding for fast time-to-value. Backfill DMs should see inquiry value within hours of bulk upload. Fresh-start DMs should see value after session 1. |
| $50 onboarding fee suppresses conversion | Medium | Monitor conversion data. The fee covers real infrastructure cost (backfill ingestion). Adjust based on early data — could offer first-campaign discount or waive for small campaigns. |

**Resource Risks:**

| Risk | Severity | Mitigation |
|------|----------|------------|
| 2-person team, large surface area | High | The SPA is the only new build; backend exists. Use component library (not custom UI from scratch). Focus on core flows first, polish later. |
| 3-month timeline slip | Medium | Hard-scope the MVP. Extended tooling is explicitly Growth phase. If timeline is tight, defer: plot thread tracker, advanced billing views, notification preferences. |

## Functional Requirements

This section defines the capability contract for the DndMaster Web Application SPA. FRs prefixed with "M-" reference corresponding requirements from the master PRD. FRs prefixed with "W-" are new to this web app PRD. All FRs specify WHAT capability exists, not HOW to implement it.

**Phase tags:** [MVP] = must ship at launch. [Growth] = post-MVP extended tooling. No phase tag = MVP default.

### 1. Sign-Up and Onboarding — DM

- W-FR1: DM can create an account with email, password, name, date of birth, and privacy consent [MVP] (ref M-FR27-29)
- W-FR2: System restricts account creation based on minimum age requirements [MVP] (ref M-FR29)
- W-FR3: DM provides payment information during account creation via hosted payment form [MVP] (ref M-FR30)
- W-FR4: DM selects a campaign plan (new campaign vs. backfill) with guidance explaining the difference [MVP] (ref M-FR31)
- W-FR5: DM names and initializes their first campaign during onboarding [MVP] (ref M-FR33)
- W-FR6: Campaign landing page detects empty state (no evidence) and displays a getting-started guide: upload artifacts, invite players, set up capture [MVP] (ref M-FR34)
- W-FR7: DM can send email invites to players with a character assignment per invite [MVP] (ref M-FR35)

### 2. Sign-Up and Onboarding — Player

- W-FR8: Player receives an email invite with a link to join a specific campaign [MVP] (ref M-FR36)
- W-FR9: Player creates an account through the invite link with email, password, name, DoB, privacy consent, and payment [MVP] (ref M-FR37-38)
- W-FR10: Player lands on their campaign page pre-linked to the character the DM assigned in the invite [MVP] (ref M-FR39)

### 3. Campaign Landing and Navigation

- W-FR11: DM landing page shows a campaign selection page when the DM belongs to multiple campaigns [MVP] (ref M-FR48)
- W-FR12: DM campaign landing shows a summary of the last session or most recently ingested content [MVP] (ref M-FR49)
- W-FR13: Pending tasks (canonical approvals, fact reviews, other DM actions) are prominently displayed on the DM landing page [MVP] (ref M-FR50)
- W-FR14: Inquiry chat panel is available on the campaign landing page with character image backdrop and conversational bubbles [MVP] (ref M-FR51, app-vision)
- W-FR15: Sidebar navigation shows all 8 domains (PCs, NPCs, Locations, Lore, Hooks, Timeline, Inventory, DM-Notes) for entity browsing [MVP] (ref M-FR52)
- W-FR16: Player landing page shows their characters across campaigns for selection [MVP] (ref M-FR61)
- W-FR17: Player campaign landing shows entity browsing filtered to character-scoped knowledge [MVP] (ref M-FR62)
- W-FR18: Player campaign landing includes inquiry chat for character-scoped questions [MVP] (ref M-FR63)
- W-FR19: Player has access to their personal backstory and character-specific information on their landing page [MVP] (ref M-FR64)
- W-FR20: Player's character name and campaign name are displayed on the page [MVP] (ref M-FR66)
- W-FR21: Player landing page shows the most recent session recap [MVP] (ref M-FR67)

### 4. Entity Pages and Browsing

- W-FR22: Each entity has a dedicated page with a human-readable narrative write-up [MVP] (ref M-FR40)
- W-FR23: Entity write-ups are pre-computed and cached — no LLM calls on page load [MVP] (ref M-FR45)
- W-FR24: Every entity page displays: quick identity (name, type, first encountered, last seen), summary, key bullet points, relationships to other entities [MVP] (ref M-FR42)
- W-FR25: Each entity page includes an entity portrait — DM-uploaded image or placeholder/template image representing the entity type [MVP] (app-vision, PO decision #4)
- W-FR26: Each entity page includes a contextual inquiry window scoped to that entity [MVP] (ref M-FR71)
- W-FR27: Locations support hierarchy navigation — drill through from region to city to district to building [MVP] (ref M-FR43)
- W-FR28: Campaign-level search bar with type-ahead search across all entities, including disambiguation for matching names [MVP] (ref M-FR44)
- W-FR29: System supports entity types: NPCs, Locations, Lore, Hooks, Timeline Events, Inventory, PCs, DM Notes [MVP] (ref M-FR46)
- W-FR30: Each entity type is organized under its corresponding domain for browsing [MVP] (ref M-FR47)
- W-FR31: DM-only entities and facts are visually denoted as DM-specific content [MVP] (ref M-FR55)

### 5. Chat / Inquiry Interface

- W-FR32: User can ask natural language questions and receive evidence-cited answers [MVP] (ref M-FR68)
- W-FR33: Chat interface maintains persistent message history per user per campaign [MVP] (ref M-FR69)
- W-FR34: Answers are scoped to the user's visibility level — DM sees all, players see character-scoped knowledge [MVP] (ref M-FR70)
- W-FR35: System streams inquiry responses in real-time with conversational bubble presentation [MVP] (ref M-FR72, app-vision)
- W-FR36: Inquiry responses include evidence citations linking to source material [MVP] (knowledge-brief)
- W-FR37: Contextual inquiry on entity pages is pre-scoped to that entity's context [MVP] (ref M-FR71)

### 6. Artifact Upload and Ingestion Review Workflow

**Upload Workflow:**

- W-FR38: DM can upload artifacts via drag-and-drop or file picker, with multi-file selection [MVP] (ref M-FR5)
- W-FR39: DM selects a content category for each upload (lore, transcripts, backstories, DM notes, campaign details) [MVP] (ref M-FR5)
- W-FR40: Content category determines default visibility (lore/campaign = party-visible, DM notes = DM-only, backstories = player + DM, transcripts = party-visible) [MVP] (ref M-FR98)
- W-FR41: System suggests artifact names based on file names — DM confirms or edits before ingestion launches [MVP] (ref M-FR7)
- W-FR42: DM assigns an origin date to every uploaded artifact [MVP] (ref M-FR8)
- W-FR43: DM assigns a session number to session transcripts during upload [MVP] (ref M-FR97)
- W-FR44: System recommends an ingestion ordering for new campaigns (world lore first, then backstories, then transcripts) [MVP] (ref M-FR6)
- W-FR45: DM can view an upload queue showing artifacts in states: queued, processing, complete, failed [MVP]
- W-FR46: DM can view ingestion progress per artifact with real-time status updates [MVP] (ref M-FR11)
- W-FR47: System displays clear error messaging when an upload fails, with the option to retry [MVP]
- W-FR48: System sends notification when ingestion processing completes for an artifact [MVP] (ref M-FR133)

**Ingestion Review Workflow (post-extraction):**

- W-FR49: DM can override default visibility on individual artifacts [MVP] (ref M-FR99)
- W-FR50: DM reviews and approves extracted facts before they enter the queryable knowledge base — no facts go live without DM approval [MVP] (ref M-FR100, M-FR102)
- W-FR51: DM can override visibility on individual facts during review [MVP] (ref M-FR101)

### 7. DM Curation Tools

The DM curation workflow is the trust engine of DndMaster. The ingestion pipeline (canonical naming approval, then fact review, then publish) is what makes the knowledge base trustworthy. These workflows must feel lightweight — curation, not data entry.

**Canonical Name Approval Workflow:**

- W-FR52: System surfaces a queue of new/unknown proper nouns from extraction for DM canonical name approval [MVP] (ref M-FR10)
- W-FR53: DM can confirm a suggested canonical spelling, correct it (e.g., "Carnegie Melon" to "Carnegie Mellon"), or dismiss it [MVP]
- W-FR54: DM can link name variants/aliases to a single canonical entity (e.g., "Mal", "Maleavictus", "Maleavictus Kane" all resolve to one entity) [MVP] (ref M-FR105)
- W-FR55: DM has a canonical name management page — browse all entities and aliases, edit names, merge duplicates, split incorrectly merged entities [MVP] (ref M-FR57, M-FR104-108)
- W-FR56: The canonical approval queue displays pending count as a badge/notification on the DM landing page [MVP]
- W-FR57: System updates all associated facts and relationships when entities are merged or split [MVP] (ref M-FR108)

**Fact Review and Correction Workflow:**

- W-FR58: DM has a fact review page — review pending facts from recent ingestion, approve, reject, or edit before publishing [MVP] (ref M-FR59)
- W-FR59: DM can correct any extracted fact — corrections supersede the original fact with a full audit trail. The original fact is preserved as superseded, not deleted [MVP] (ref M-FR12)
- W-FR60: DM can inject new authoritative facts directly as first-class evidence ("the DM said so" as an evidence source) [MVP] (ref M-FR13)
- W-FR61: DM can view any fact's provenance — the original source text it was derived from, including which evidence source and chunk [MVP] (ref M-FR21)
- W-FR62: Fact review page highlights facts that may need attention (low confidence, potential conflicts with existing facts) [MVP]

**Evidence and Visibility Management:**

- W-FR63: DM has an evidence management page — view all evidence sources, ingestion status, and perform actions (approve, reject, rollback, rename, set/edit origin date, recategorize, delete) [MVP] (ref M-FR53, M-FR58)
- W-FR64: DM can toggle visibility on published evidence and facts [MVP] (ref M-FR54)
- W-FR65: DM-only material is visually denoted as DM-specific throughout all views [MVP] (ref M-FR55)
- W-FR66: All DM edits are audit-logged with user attribution [MVP] (ref M-FR56)

### 8. Session Recaps

- W-FR57: DM can browse session recaps on a dedicated page [MVP] (ref M-FR60)
- W-FR58: Player can browse session recaps on a dedicated page [MVP] (ref M-FR65)
- W-FR59: DM can review and edit auto-generated session recaps before they become visible to players [MVP] (PO decision #2, app-vision)
- W-FR60: Session recaps are not visible to players until the DM publishes them [MVP] (PO decision #2)

### 9. Plot Thread Tracker

- W-FR61: DM can view a list of all active, dormant, and resolved plot hooks [MVP] (app-vision, PO decision #5)
- W-FR62: Plot hooks display status (active/dormant/resolved), introduction session, and connected entities [MVP]
- W-FR63: DM can update hook status (activate, mark dormant, resolve) [MVP]
- W-FR64: [Growth] Plot thread tracker displays a visual overview with dependency mapping between hooks [Growth] (PO decision #5)

### 10. Campaign Management

- W-FR65: DM can create a new campaign [MVP] (ref M-FR109)
- W-FR66: DM can archive or delete a campaign with warnings about downstream impact [MVP] (ref M-FR110)
- W-FR67: DM can assign characters to players within a campaign [MVP] (ref M-FR111)
- W-FR68: DM can assign roles (DM, Player) to campaign members [MVP] (ref M-FR112)
- W-FR69: DMs and players can belong to multiple campaigns simultaneously [MVP] (ref M-FR113-114)
- W-FR70: DM can remove members from a campaign [MVP] (ref M-FR115)
- W-FR71: Player can leave a campaign voluntarily [MVP] (ref M-FR116)

### 11. Billing Management

- W-FR72: DM (Owner) can view and manage their subscription per campaign [MVP] (ref M-FR73)
- W-FR73: Users can view their current billing across all campaigns they belong to [MVP] (ref M-FR74)
- W-FR74: DM can see how many members are in their campaign and the impact on their rate [MVP] (ref M-FR75)
- W-FR75: Users can update their payment method [MVP] (ref M-FR76)
- W-FR76: Users can view payment history [MVP] (ref M-FR77)
- W-FR77: User can view their current payment method on file (masked/compliant display) [MVP] (ref M-FR78)
- W-FR78: User can activate or deactivate campaigns with billing adjustments [MVP] (ref M-FR79)
- W-FR79: User can view billing breakdown per campaign [MVP] (ref M-FR80)
- W-FR80: Per-campaign, per-user billing — DM pays a base rate that decreases as members join. Players pay a fixed rate per campaign. No free tiers. No unlimited tiers. [MVP] (ref M-FR81-83)

### 12. User Settings and Account Management

- W-FR81: User can manage contact information (email, name) [MVP] (ref M-FR84)
- W-FR82: User can view their active and inactive campaigns [MVP] (ref M-FR85)
- W-FR83: DM can view the roster of players and assigned characters per campaign [MVP] (ref M-FR86)
- W-FR84: DM can reassign a player to a different character [MVP] (ref M-FR87)
- W-FR85: User can manage notification preferences (email on/off, text opt-in, per-type controls) [MVP] (ref M-FR88)
- W-FR86: User can manage privacy settings and request account/data deletion (GDPR) [MVP] (ref M-FR89)
- W-FR87: DM can manage speaker identification configuration per campaign [MVP] (ref M-FR90)
- W-FR88: User can authenticate and log in securely via auth provider [MVP] (ref M-FR118)
- W-FR89: User can reset their password via email link [MVP] (ref M-FR119)
- W-FR90: Accounts are identified by email — existing accounts accepting new campaign invites are added to the campaign under their existing account [MVP] (ref M-FR117)

### 13. Notifications

- W-FR91: System displays in-app notifications for pending DM actions (canonical approvals, fact reviews) [MVP] (ref M-FR135)
- W-FR92: System sends email notifications when ingestion completes [MVP] (ref M-FR133)
- W-FR93: System sends email notifications when a new session recap is available [MVP] (ref M-FR134)
- W-FR94: System sends email notifications for campaign invites [MVP] (ref M-FR136)
- W-FR95: Text notifications available as opt-in for all notification types [MVP] (ref M-FR137)

### 14. Security and Content

- W-FR96: System scopes inquiry LLM to campaign context only — rejects off-topic queries [MVP] (ref M-FR122)
- W-FR97: System rate limits queries per user per hour/day [MVP] (ref M-FR123)
- W-FR98: System validates uploaded files by type (magic bytes), size, and decompression limits [MVP] (ref M-FR125-128)
- W-FR99: User-generated content disclaimer displayed — DndMaster stores and processes but does not moderate campaign content [MVP] (ref M-FR130)
- W-FR100: Campaign data deletion follows DM ownership — DM deletes campaign, players lose access, GDPR deletion honored [MVP] (ref M-FR131)

### 15. Extended Player Tooling [Growth]

- W-FR101: [Growth] Player can request character optimization guidance — build suggestions informed by character class, level, play style, and party composition
- W-FR102: [Growth] Player can request roleplay coaching — character motivation analysis, reaction suggestions, in-character guidance
- W-FR103: [Growth] Player can view combat effectiveness analysis — patterns from transcripts, spell usage, tactical suggestions
- W-FR104: [Growth] Player can view party synergy analysis — how their character fits the party dynamic, complementary tactics
- W-FR105: [Growth] Player can view character development arcs — growth tracking across sessions, unresolved personal hooks, relationship evolution

### 16. Extended DM Tooling [Growth]

- W-FR106: [Growth] DM can use session builder — AI-assisted session planning that pulls relevant NPCs, locations, and plot threads based on selected hooks or themes
- W-FR107: [Growth] DM can use world crafting — generate new locations, NPCs, factions, and lore consistent with existing campaign knowledge
- W-FR108: [Growth] DM can manage an NPC name bank — pre-store names for future NPCs so canonical mappings exist before they appear in transcripts
- W-FR109: [Growth] DM can use encounter design — build encounters tuned to party level, composition, and play style
- W-FR110: [Growth] DM can use NPC workshop — flesh out NPC backstories, motivations, and secrets before they appear in-game
- W-FR111: [Growth] Extended tooling responses leverage existing graph data to minimize additional LLM calls (PO decision #14)

### 17. Immersive UX

- W-FR112: Campaign landing inquiry chat displays the user's character image as a backdrop [MVP] (app-vision)
- W-FR113: Chat messages appear as conversational bubbles (messenger-style) [MVP] (app-vision)
- W-FR114: Entity pages display entity portraits (DM-uploaded or placeholder/template images) [MVP] (PO decision #4)
- W-FR115: Application uses a dark fantasy visual theme consistent with TTRPG aesthetic [MVP] (app-vision)
- W-FR116: DM can upload images for entities (character portraits, location art) [MVP] (prd-future-considerations)
- W-FR117: Player can upload an image for their character [MVP] (prd-future-considerations)

## Non-Functional Requirements

### Performance

| Metric | Target | Context |
|--------|--------|---------|
| Entity page render | <1s | Content is pre-computed at ingestion time (W-FR23). No LLM calls on page load. |
| Inquiry first token | <500ms | Streaming response initiation. Users expect chat-like responsiveness. |
| Inquiry full response | <10s | Typical campaign query. Complex cross-session queries may take longer. |
| SPA initial load | <3s broadband, <5s 4G | Players load the app at the table on mobile. Fast load is critical for table-side use. |
| Route transitions | <200ms | SPA navigation between pages should feel instant. |
| Search type-ahead | <300ms | Entity search results appear as the user types. |
| File upload feedback | Immediate progress | Large bulk uploads (backfill DMs) need upload progress indication. |
| Ingestion progress updates | <5s latency | Real-time status changes reflected in the UI within 5 seconds of backend state change. |

### Security

Extends the security requirements defined in [Web Application Requirements > Security](#security). Measurable quality targets:

| Requirement | Specification |
|-------------|--------------|
| Data in transit | TLS 1.2+ for all connections between SPA and API |
| Authentication | JWT via auth provider. Tokens stored in httpOnly cookies or secure storage. Automatic refresh before expiry. |
| Authorization | Server-side role enforcement on every API request. SPA does not perform authorization decisions — it trusts the API response. |
| Visibility enforcement | DM-secret filtering is a server-side security boundary. The API never includes DM-only facts in player responses. No client-side visibility filtering. Zero tolerance for visibility leaks — any DM-secret exposed to a player is a critical severity bug. |
| XSS prevention | All rendered content sanitized, especially LLM-generated text (inquiry responses, entity write-ups). Content Security Policy headers. |
| CSRF | SameSite cookie attribute or CSRF tokens on state-changing requests. |
| Payment data | PCI compliance via Stripe hosted forms. No raw card data touches the SPA or backend. |
| File upload | Client-side validation (type, size) for UX; server-side validation (magic bytes, malware scan, size limits) for security. |
| Session management | Idle timeout with re-authentication. Campaign context bound to authenticated session. |

### Scalability

| Milestone | Users | Campaigns | Key Considerations |
|-----------|-------|-----------|-------------------|
| Launch | 5-60 | 1-10 | Single instance, all manual |
| Early traction | 60-600 | 10-100 | SPA serves static assets from CDN. API handles concurrent queries. |
| Growth | 600-3,000 | 100-500 | CDN caching of pre-computed entity content. API auto-scaling. |
| Target | 3,000-9,000 | 500-1,500 | Full CDN distribution. API cluster. Consider edge caching for entity pages. |

The SPA itself scales trivially (static assets on CDN). The scaling pressure is on the API and database, which are outside this PRD's scope. The SPA should be designed to:
- Cache pre-computed entity content aggressively (invalidate on ingestion)
- Paginate entity lists and search results
- Lazy-load domain sections and images
- Handle API rate limit responses gracefully

### Accessibility

WCAG 2.1 AA compliance target.

| Area | Requirement |
|------|------------|
| Keyboard navigation | All interactive elements reachable and operable via keyboard. Tab order follows visual layout. |
| Screen readers | Semantic HTML. ARIA labels for custom components (chat interface, entity cards). Live regions for streaming inquiry responses. |
| Color contrast | Minimum 4.5:1 for normal text, 3:1 for large text. Dark fantasy theme must meet contrast requirements. |
| Focus indicators | Visible focus indicators on all interactive elements. |
| Text scaling | UI remains functional at 200% text zoom. |
| Motion | Respect prefers-reduced-motion for animations. |
| Forms | All form fields have associated labels. Error messages are descriptive and programmatically associated. |

### Integration

| System | Integration Type | SPA Responsibility |
|--------|-----------------|-------------------|
| C#/.NET Backend API | REST (port 8080) | All data fetching, mutations, and real-time communication via the backend API |
| Auth Provider (e.g., Clerk) | SDK integration | Token acquisition, refresh, user session management, invite flow |
| Stripe | Hosted checkout / customer portal | Redirect to Stripe for payment, display billing info from API |
| Real-time (SSE/WebSocket) | Streaming connection | Inquiry response streaming, ingestion progress updates |
| Image storage | API-mediated upload | Entity portrait upload, character image upload — SPA handles file selection and upload progress, backend handles storage |

### Reliability

| Requirement | Target |
|-------------|--------|
| Availability | 99.5% uptime (startup-appropriate) |
| Data loss prevention | SPA never caches write operations client-side. All mutations go through the API immediately. |
| Error handling | Graceful degradation when API is unreachable. Clear error messaging. Retry logic for transient failures. |
| Offline behavior | The SPA is not offline-capable. If the API is unreachable, inform the user clearly. No offline-first architecture. |
| Browser crash recovery | Chat history persisted server-side (W-FR33). No client-side state loss on refresh. |

