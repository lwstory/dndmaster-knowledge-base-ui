---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-02b-vision', 'step-02c-executive-summary', 'step-03-success', 'step-04-journeys', 'step-05-domain', 'step-06-innovation', 'step-07-project-type', 'step-08-scoping', 'step-09-functional']
inputDocuments:
  - 'bmad_output/planning-artifacts/product-brief-DndMaster.md'
  - 'bmad_output/planning-artifacts/product-brief-DndMaster-distillate.md'
  - 'bmad_output/brainstorming/brainstorming-session-2026-03-26-001.md'
  - 'bmad_output/business-model-canvas.md'
documentCounts:
  briefs: 2
  research: 0
  brainstorming: 1
  projectDocs: 0
classification:
  projectType: 'SaaS B2C'
  domain: 'General (Entertainment/TTRPG)'
  complexity: 'Medium'
  projectContext: 'Greenfield'
workflowType: 'prd'
---

# Product Requirements Document - DndMaster

**Author:** Leonard
**Date:** 2026-03-28

## Executive Summary

DndMaster is a campaign knowledge platform for tabletop RPG game masters. Upload session transcripts, DM notes, lore documents, and handouts — carefully layered AI extraction structures everything into a living knowledge base of NPCs, locations, plot hooks, timeline events, and relationships. Every fact traces to its source. Every answer comes with citations. The DM's job shifts from data entry to lightweight curation.

The system works well out of the box and improves with minimal DM input. Multi-lens AI extraction identifies entities, resolves canonical names against the campaign's growing dictionary, and flags ambiguities for DM confirmation. Fact-level provenance, temporal supersession, and DM-secret visibility filtering make the knowledge base trustworthy and shareable. Players query the campaign for anything their character knows — no spoilers, no bugging the DM.

### The Problems DndMaster Solves

**Note-taking burdens the table.** Someone sacrifices their play experience to capture incomplete details — DndMaster lifts that burden with automated transcript ingestion that captures everything.

**DM prep is consumed by continuity reconstruction.** DMs spend hours reviewing past sessions instead of creating new content — DndMaster gives instant, cited answers to any campaign question and helps cover planning gaps: unique city features, town politics, NPC names, and unresolved threads are all at the DM's fingertips.

**Campaign knowledge is scattered and unsearchable.** Artifacts live across Google Docs, OneNote, Discord, and handwritten notes — DndMaster consolidates everything into a single, queryable knowledge base.

**AI tools produce flat summaries, not knowledge.** Competitors generate recaps but can't track that an NPC's loyalty was revealed as a lie three sessions later — DndMaster maintains fact-level provenance with temporal awareness, so the knowledge base reflects the actual state of the campaign.

### What Makes This Special

1. **Zero-effort ingestion** — any artifact format (transcripts, docs, PDFs, photos of handwritten notes), AI structures it automatically. Campaign-specific vocabulary improves with every session.

2. **Graph-native knowledge** — facts stored with typed relationships, evidence provenance, and temporal lifecycle. Cross-session relational questions are graph traversals, not fuzzy similarity searches over documents.

3. **DM-secret visibility filtering** — fact-level access control with an in-game reveal lifecycle. No competitor has this.

### Market Context

The TTRPG market is $2.3B and growing at 12% annually, with 50M+ active players. Existing tools are manual wikis (World Anvil, Kanka) or shallow AI producing flat summaries (Archivist, SessionKeeper). No product combines automated ingestion with graph-native knowledge. DndMaster fills that gap with a working proof of concept validated across two live campaigns, 60+ evidence sources, and 1,600+ structured facts.

## Project Classification

| Dimension | Value |
|-----------|-------|
| **Project Type** | SaaS B2C (Web Application) |
| **Domain** | Entertainment / TTRPG |
| **Complexity** | Medium — technically sophisticated (graph DB, multi-lens AI, visibility filtering) but no regulatory compliance requirements |
| **Project Context** | Greenfield — new product informed by a working proof of concept |

## Success Criteria

### User Success

**DM aha moment:** Query the knowledge base about a detail from sessions ago and get a cited, accurate answer — without digging through notes or transcripts.

**Player aha moment:** Ask a question about their own backstory or a historical campaign fact at the table and get an immediate, character-scoped answer — easing the burden on the DM.

**Session recaps:** DM reads AI-generated session notes to the table as a recap. Players show up informed without anyone having taken notes.

### Business Success

| Metric | 3 Months | 6 Months | 12 Months |
|--------|----------|----------|-----------|
| Paying campaigns | 100 | 500 | 1,500 |
| Cohort retention (monthly) | — | >70% | >70% |
| Referral-sourced campaigns | — | — | >20% of new activations |

**Key segmentation:** Track retention separately for campaigns starting fresh vs. those backfilling existing artifacts — the value curve is different.

**Future metric:** DM prep time reduction (before/after study) — high-value marketing data once user base is established.

### Technical Success

- **Extraction accuracy:** High 90s% accuracy rate with near-zero hallucination at launch
- **Ingestion speed:** Bulk backfill of 25+ transcripts completes within a day. Ongoing single-session ingestion — from upload through DM review (canonical spellings, entity confirmation) to complete knowledge base update — within 30 minutes.
- **Cost optimization:** Improve unit economics from PoC baseline — tiered model selection, lens count optimization, batch processing

### Measurable Outcomes

- Users who complete 5+ sessions retain at meaningfully higher rates — track this as the activation threshold
- DM queries per week as engagement signal — active DMs are asking questions between sessions
- Player adoption rate per campaign — percentage of table that signs up after DM creates the campaign

## Product Scope

### MVP

The product that launches: capture plugins, AI extraction pipeline, knowledge base with inquiry, session recaps, DM curation tools, DM-secret visibility, multi-tenant web app, marketing site, admin/billing, onboarding flow. Barrier to entry is near-zero — install the plugin, play, knowledge appears.

### Growth (Post-MVP)

Visual campaign experience (interactive entity graph, timeline, NPC network, hook tracker), DM Co-Pilot suite (session prep assistant, encounter design, NPC workshop), user feedback portal.

### Vision

Player-filtered answers, TTRPG rules query engine, system-agnostic expansion (Pathfinder, Call of Cthulhu), public campaign viewer for content creators.

## User Scenarios

### Scenario 1: Fresh-Start DM

- **Setup:** Creates account, names campaign. Character names, context, and artifacts are all optional — skips them. Installs Discord bot and configures transcription speaker identification. Under 5 minutes.
- **Session 1:** Session plays with bot capturing. Session concludes. DM confirms canonical names and extraction pipeline completes ingestion. Session 1 knowledge is now available for inquiry. Session 1 recap is generated.
- **First inquiry:** Even from session 1, the DM or players can query the knowledge base — who did we meet, what did they say, what hooks are open.
- **Ongoing:** Queries increase naturally as sessions accumulate and more details need to be recalled. The canonical dictionary grows richer with each session, reducing name confirmations over time.
- **Ongoing corrections:** As the DM uses the system, they may spot incorrect captures and submit corrections — facts are superseded with an audit trail, not deleted.

### Scenario 2: Backfill DM

- **Setup:** Creates account, names campaign. Uploads existing transcripts and artifacts in bulk (could be 30+ sessions of material from Google Drive, OneNote, etc.).
- **Batch processing:** Bulk ingestion runs over the course of the day. DM receives progress notifications as batches complete.
- **Canonical approval:** System surfaces a large queue of proper nouns — character names, locations, factions. DM works through confirmations. This is the heaviest manual step for backfill.
- **First inquiry:** Once ingestion completes, the DM can query across the full history of their campaign — details that would have required digging through dozens of documents.
- **Ongoing corrections:** As the DM uses the system, they may spot incorrect captures and submit corrections — facts are superseded with an audit trail, not deleted.
- **Transition to live:** DM installs the Discord bot for future sessions. From here, the ongoing cycle matches Scenario 1 — and the canonical dictionary is already rich from the backfill, so name confirmations are minimal.

### Scenario 3: Player

- **Invite:** Receives an email invite from the DM. Clicks the link, creates an account (or links to existing), and is assigned to their character.
- **At the table:** Mid-session, the player queries the knowledge base from their phone — "what do I know about this faction?" — and gets an instant, character-scoped answer without interrupting the game or bugging the DM.
- **Between sessions:** Reads the auto-generated session recap before the next game. Queries backstory details, item tracking, or historical facts on their own time.
- **DM secrets stay hidden:** The player only sees what their character knows. No spoilers, no accidental reveals.

### Scenario 4: Support Admin — Ingestion Failure

- **Alert:** A DM reports their latest session didn't process. Support admin opens the admin dashboard and locates the campaign.
- **Diagnosis:** Ingestion job shows a failed status with error log. Admin identifies the root cause — malformed transcript, extraction error, or pipeline failure.
- **Resolution:** Admin triggers a reingest of the affected session. Pipeline completes successfully. Admin verifies new facts appeared and recap was generated.
- **Notification:** DM is notified that processing is complete. No data lost.

### Scenario Requirements Summary

| Scenario | Key Capabilities |
|----------|-----------------|
| **Fresh-Start DM** | Account/campaign creation, Discord bot install + speaker ID config, canonical name approval, session recap generation, natural language inquiry, DM fact corrections |
| **Backfill DM** | Bulk artifact upload, batch ingestion pipeline, canonical approval queue, progress notifications, DM corrections, capture plugin install |
| **Player** | Email invite flow, character assignment, character-scoped inquiry, mobile-responsive UI, session recap access |
| **Support Admin** | Admin dashboard, ingestion job status/logs, reingest/replay, campaign-level diagnostics |

### Research Items

- **Campaign dissolution factors** — research what causes D&D groups to disband, to inform retention strategy and identify preventable churn triggers.
- **Session scheduling** — potential quick win: automated scheduler ensuring sessions are planned in advance, selected by the DM. Could also manage session numbering as a convenience feature.

## Domain-Specific Requirements

- **Payment processing:** PCI DSS compliance via Stripe (or equivalent) — never handle raw card data, delegate to certified payment processor
- **User privacy / PII:** Account data (email, name), voice recordings (if captured via plugins), campaign content. Requires privacy policy, data retention policy, and GDPR compliance if serving EU users (right to deletion, data export on request)
- **Campaign data sensitivity:** Transcripts contain real conversations — personal jokes, off-topic discussion, real voices. Consent model needed for audio capture. Data isolation between campaigns is already architectural.
- **Children's privacy:** TTRPG players can be minors. COPPA considerations if under-13 users are possible — may need age gating or parental consent

## Innovation

1. **Multi-lens AI extraction into a knowledge graph** — not summarization, not RAG, not a wiki. Domain-specific agents produce structured, linked, provenance-tracked facts.
2. **Fact-level visibility filtering with reveal lifecycle** — no competitor has this. It's what makes the platform shareable with players.
3. **Campaign-specific vocabulary that improves over time** — canonical name dictionary as a compounding accuracy advantage.
4. **Validation:** PoC validated across 2 campaigns, 60+ evidence sources, and 1,600+ structured facts with near-zero hallucination.

## Web App Requirements

- **Architecture:** Three separate SPAs — marketing site, user application, internal admin
- **Browser support:** Modern browsers (Chrome, Firefox, Safari, Edge)
- **Real-time:** Inquiry responses stream in real-time. Ingestion progress updates delivered to the user. Implementation approach decided at architecture phase.
- **Accessibility:** WCAG compliance accounted for
- **Tenant model:** Database per campaign — clean isolation, independent lifecycle, easy to archive/delete
- **Roles:** Admin, DM, Player, Observer (descending access). Owner is a billing attribution on the DM role, not a separate role.
- **Billing model:** Per-campaign, per-user (Approach A). Owner pays a base rate per campaign that decreases as members join. Players, Co-DMs, and Observers each pay a fixed rate per campaign they belong to. No unlimited tiers. No free tiers — queries cost money. Exact price points deferred until cost modeling is complete.
- **Integrations:** Discord bot, Google Meet extension, STT provider, payment processor, email service, auth provider — all evaluated on merit, no vendor assumptions
- **Tech stack:** TBD — all decisions evaluated during architecture phase

## Security & Risk Requirements

| Category | Requirement |
|----------|------------|
| **Query abuse** | Scope inquiry LLM to campaign context only, reject off-topic queries, rate limit per hour/day |
| **Prompt injection** | Pre-filter all uploaded artifacts before processing |
| **File upload security** | Malware scanning, file type validation (magic bytes), size limits per upload and per campaign, decompression limits |
| **Audio capture limits** | Session duration limits, idle detection, DM-initiated start/stop |
| **Content policy** | User-generated content disclaimer — DndMaster stores and processes but does not moderate campaign content |
| **Campaign deletion** | Data owned by the DM. DM deletes campaign, players lose access. GDPR right-to-deletion honored. |
| **LLM vendor strategy** | Claude primary, architecture portable to other providers if needed |
| **Capture redundancy** | Consider native audio capture within the system as fallback to Discord/Meet plugins |

## Project Scoping & Phased Development

### MVP Strategy

Problem-solving MVP — prove that automated ingestion into a queryable knowledge base delivers value that manual note-taking and flat AI summaries cannot. The PoC validates the core pipeline; the MVP productionizes it with a real web app, capture plugins, and multi-tenant billing. MVP must support all four scenarios: Fresh-start DM, Backfill DM, Player, Support Admin.

### Phase Breakdown

| Phase | Focus | Additions from PRD |
|-------|-------|-------------------|
| **1 — MVP** | Product: capture, extraction, inquiry, recaps, DM tools, visibility, web app | File upload security, query scoping, prompt injection pre-filters, audio capture limits |
| **2 — Go-to-Market** | Marketing site, sign-up, onboarding, player invite flow | |
| **3 — Operations** | Admin dashboard, rollback, reingest, billing, user management | |
| **4 — Feedback** | User feedback portal | |
| **5 — Depth** | Visual campaign experience, DM Co-Pilot suite | |
| **6 — Expansion** | Player-filtered answers, rules engine, system-agnostic, public viewer | |

### Research Items (Deferred Decisions)

- Native audio capture as plugin fallback — scope and priority TBD
- Session scheduling as retention feature
- Campaign dissolution factors for churn prevention

## Functional Requirements

**137 FRs across 18 capability areas.** This section defines the capability contract for the entire product. UX designers will only design what's listed here. Architects will only support what's listed here. Epic breakdown will only implement what's listed here.

### 1. Session Capture

- FR1: DM can capture session transcripts from Discord
- FR2: DM can capture session transcripts from Google Meet
- FR3: DM can configure speaker identification — either during capture setup or as part of the ingestion step
- FR4: System delivers a transcript with speaker attribution after a session concludes

### 2. Artifact Ingestion

- FR5: DM can upload artifacts through category-specific ingestion paths (lore, transcripts, backstories, DM notes, campaign details) with multi-file selection
- FR6: System recommends an ingestion ordering for new campaigns: world lore first, then backstories and DM content, then session transcripts
- FR7: System suggests artifact names based on file names — DM confirms or edits before ingestion launches
- FR8: Every uploaded artifact has an origin date assigned by the DM
- FR9: System runs multi-lens AI extraction on uploaded artifacts to produce structured facts
- FR10: System surfaces new/unknown proper nouns for DM canonical name approval before committing facts
- FR11: DM can view ingestion progress and receive notifications on completion
- FR12: DM can correct any extracted fact — corrections supersede the original with an audit trail
- FR13: DM can inject authoritative facts directly as first-class evidence
- FR14: System generates a narrative session recap from artifacts tagged to a session after ingestion completes
- FR15: System automatically retries failed ingestion jobs on the backend
- FR16: System alerts operations when ingestion jobs are stuck or repeatedly failing

### 3. Knowledge Base

- FR17: System stores facts with typed relationships between entities (NPCs, locations, factions, hooks, etc.)
- FR18: Every fact links to its source evidence — provenance is always traceable
- FR19: Facts have a temporal lifecycle — active, superseded, or contested
- FR20: System automatically resolves entity aliases to a single canonical entity
- FR21: DM can view any fact's provenance — the original source text it was derived from
- FR22: Facts support DM-secret visibility — DM sees everything, players see only what their character knows
- FR23: DM can reveal secrets to specific players or the whole party through a reveal lifecycle
- FR24: System implements a hardened, production-ready Neo4j schema — formalized node types, relationship types, constraints, and indexes
- FR25: System optimizes the ingestion lens pipeline for cost and performance — model selection per lens, batch processing, token efficiency
- FR26: System has a finalized set of extraction lenses with documented roles, ownership boundaries, and output schemas

### 4. Sign-Up & Onboarding — DM

- FR27: DM can create an account — the only self-service account creation path
- FR28: System collects date of birth and presents privacy/consent information during account creation
- FR29: System restricts account creation based on minimum age requirements
- FR30: DM provides payment information during account creation
- FR31: DM selects a campaign plan (new campaign vs. backfill) with guidance explaining the difference
- FR32: DM can change their campaign plan selection at a later date
- FR33: DM names and initializes their first campaign during onboarding
- FR34: Campaign landing page detects empty state (no evidence) and displays a three-step getting started guide: upload artifacts, invite players, set up capture (Discord/Google Meet)
- FR35: DM can send email invites to players with a character assignment per invite

### 5. Sign-Up & Onboarding — Player

- FR36: Player receives an email invite with a link to join a specific campaign
- FR37: Player creates an account through the invite link — email, password, name, DoB, privacy consent
- FR38: Player provides payment information during account creation
- FR39: Player lands on their campaign page pre-linked to the character the DM assigned in the invite

### 6. Entity Pages

- FR40: Each entity has a dedicated page with a human-readable narrative write-up
- FR41: Entity write-ups are regenerated automatically when new evidence is ingested
- FR42: Every entity page follows a universal template — quick identity (name, type, first encountered, last seen), summary, key bullet points, relationships to other entities, and a contextual inquiry window
- FR43: Locations support hierarchy navigation — click through from region to city to district to building
- FR44: Campaign-level search bar — type-ahead search across all entities with disambiguation for matching names
- FR45: System pre-computes and caches all browsable content at ingestion time — no LLM calls on page load
- FR46: System supports the following entity types: NPCs, Locations, Lore, Hooks, Timeline Events, Inventory, PCs, DM Notes, PC Moments
- FR47: Each entity type is organized under its corresponding domain/lens for browsing

### 7. DM Campaign View

- FR48: DM landing page shows a campaign selection page when the DM belongs to multiple campaigns — skipped if only one campaign
- FR49: DM campaign landing shows a summary of the last session or most recently ingested content
- FR50: Pending tasks are prominently displayed — canonical approvals, fact reviews, or other actions requiring DM attention
- FR51: Inquiry chat is available on the landing page
- FR52: Sidebar navigation shows all domains/lenses for quick entity browsing
- FR53: DM can browse all uploaded evidence sources with human-readable names and ingestion status
- FR54: DM can toggle visibility on published evidence/facts from the evidence page
- FR55: DM-only material is visually denoted as DM-specific
- FR56: All DM edits are audit-logged with user attribution
- FR57: DM has a dedicated canonical name management page — browse all entities and aliases, edit names, merge duplicates, split incorrectly merged entities
- FR58: DM has a dedicated evidence management page — view all evidence sources, ingestion status, and perform actions: approve, reject, rollback, rename, set/edit origin date, recategorize, delete
- FR59: DM has a dedicated fact review page — review pending facts from recent ingestion, approve, reject, or edit before publishing
- FR60: DM can browse session recaps on a dedicated session recaps page

### 8. Player Campaign View

- FR61: Player landing page shows their characters across campaigns — character name + campaign name — for selection
- FR62: Player campaign landing shows entity browsing filtered to character-scoped knowledge
- FR63: Player campaign landing includes inquiry chat for character-scoped questions
- FR64: Player has access to their personal backstory and character-specific information on their landing page
- FR65: Player can browse session recaps on a dedicated session recaps page
- FR66: Player's character name and campaign are displayed on the page
- FR67: Player landing page shows the most recent session recap

### 9. Chat/Inquiry Interface

- FR68: User can ask natural language questions and receive evidence-cited answers
- FR69: Chat interface maintains persistent message history per user per campaign
- FR70: Answers are scoped to the user's visibility level — DM sees all, players see character-scoped
- FR71: Entity pages include a contextual inquiry window scoped to that entity
- FR72: System streams inquiry responses in real-time

### 10. Billing Management

- FR73: DM (Owner) can view and manage their subscription per campaign
- FR74: Users can view their current billing across all campaigns they belong to
- FR75: DM can see how many members are in their campaign and the impact on their rate
- FR76: Users can update their payment method
- FR77: Users can view payment history
- FR78: User can view their current payment method on file (masked/compliant display)
- FR79: User can activate or deactivate campaigns, with billing adjustments applied on change
- FR80: User can view billing breakdown per campaign they are charged for
- FR81: Per-campaign, per-user billing — the DM who creates the campaign is the Owner and pays a base rate that decreases as members join
- FR82: Players each pay a fixed rate per campaign they belong to
- FR83: No unlimited tiers, no free tiers

### 11. User Settings

- FR84: User can manage contact information (email, name)
- FR85: User can view their active and inactive campaigns
- FR86: DM can view the roster of players and their assigned characters per campaign
- FR87: DM can reassign a player to a different character from campaign settings
- FR88: User can manage notification preferences (email on/off, text opt-in, per-notification-type controls)
- FR89: User can manage privacy settings and request account/data deletion (GDPR)
- FR90: DM can manage speaker identification configuration per campaign

### 12. Marketing Site

- FR91: Landing page communicates the product value proposition, how it works, and key differentiators
- FR92: Pricing page displays the billing model and role-based pricing
- FR93: About us page describes the team and mission
- FR94: Contact us page provides a way to reach the team
- FR95: Marketing site is SEO-optimized for TTRPG and D&D campaign management keywords
- FR96: Landing page includes calls to action for sign-up

### 13. Ingestion Review Workflow

- FR97: DM assigns a session number to session transcripts during upload — capture plugins pre-populate this for automatically captured sessions
- FR98: Content type assigned at upload determines default visibility — lore and campaign details default to party-visible, DM notes default to DM-only, backstories default to player + DM, session transcripts default to party-visible
- FR99: DM can override default visibility on individual artifacts
- FR100: DM reviews and approves extracted facts before they go live in the knowledge base
- FR101: DM can override visibility on individual facts during review
- FR102: No facts enter the queryable knowledge base without DM approval
- FR103: System retains automatically captured transcripts — manually uploaded artifacts must be re-uploaded if deleted

### 14. Entity Management

- FR104: DM can browse all canonical entities and their aliases
- FR105: DM can edit entity names and aliases
- FR106: DM can merge two entities that are actually the same person/place/thing
- FR107: DM can split an entity that was incorrectly merged into two separate entities
- FR108: System updates all associated facts and relationships when entities are merged or split

### 15. Campaign Management

- FR109: DM can create a new campaign
- FR110: DM can archive or delete a campaign, with warnings about downstream impact
- FR111: DM can assign characters to players within a campaign
- FR112: DM can assign roles (DM, Player) to campaign members
- FR113: DMs can belong to multiple campaigns simultaneously
- FR114: Players can belong to multiple campaigns simultaneously
- FR115: DM can remove members from a campaign
- FR116: Player can leave a campaign voluntarily

### 16. Account Management

- FR117: Accounts are identified by email address — a user with an existing account who accepts a new campaign invite is added to that campaign under their existing account
- FR118: User can authenticate and log in securely
- FR119: User can reset their password via email link with verification code
- FR120: User can alternatively verify identity via phone/text link for password reset
- FR121: System sends email notifications for account and billing events (sign-up confirmation, payment receipts, billing changes)

### 17. Security & Content

- FR122: System scopes inquiry LLM to campaign context only — rejects off-topic queries
- FR123: System rate limits queries per user per hour/day
- FR124: System pre-filters all uploaded artifacts for prompt injection before processing
- FR125: System scans uploaded files for malware before storage or processing
- FR126: System validates file types by magic bytes, not just extension
- FR127: System enforces file size limits per upload and per campaign
- FR128: System enforces decompression limits on archive files
- FR129: Audio capture sessions support DM-initiated start/stop and session duration limits
- FR130: User-generated content disclaimer — DndMaster stores and processes but does not moderate campaign content
- FR131: Campaign data is owned by the DM — DM deletes campaign, players lose access, GDPR right-to-deletion honored
- FR132: LLM architecture is portable to alternative providers if needed

### 18. Notifications

- FR133: System sends email notifications when ingestion completes
- FR134: System sends email notifications when a new session recap is available
- FR135: System sends email notifications when DM has pending actions (canonical approvals, fact reviews)
- FR136: System sends email notifications for campaign invites
- FR137: Text notifications available as opt-in for all notification types
