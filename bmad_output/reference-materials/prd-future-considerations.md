---
title: "DndMaster PRD — Future Feature Candidates"
created: "2026-03-29"
status: "living document"
source: "PRD brainstorming sessions"
---

# DndMaster — Future Feature Candidates

Features identified during PRD creation for consideration in future planning.

## Campaign Health & Engagement
- Session scheduling — automated scheduler, DM selects dates, manages session numbering
- DM coaching — grounded in campaign data, help with craft improvement
- Player coaching — play style guidance, character optimization
- Character build assistance — leveraging knowledge of the character, player tendencies, campaign context
- Player engagement analysis — review player engagement patterns and offer personalized suggestions to help keep everyone engaged in the campaign. Surface disengagement signals (declining attendance, passive play) and recommend actions for the DM or player.
- Difficult situation coaching — help DMs navigate difficult interpersonal situations with players (problem player behavior, group dynamics, conflict resolution) grounded in campaign context and behavioral data
- Player self-improvement tools — help players identify how they can improve their play style, contribute more to the story, and get more out of their character

## Community & Matchmaking
- Player/DM profiles — public-facing profiles showcasing play style, experience level, campaign history, availability, and preferences
- DM seeking players (LFG post) — DM creates a listing describing their campaign style, tone, system, schedule, expectations, and open seat count; defines matching criteria (experience level, commitment, play style compatibility)
- Player seeking group (LFG post) — player creates a listing describing their play style, character preferences, availability, experience level, and what they're looking for in a campaign/DM
- Matchmaking engine — bidirectional matching based on criteria from both sides (schedule compatibility, play style alignment, campaign tone preferences, experience level, geographic proximity for in-person games, VTT platform for online games)
- Group formation tools — once matched, facilitate introductions, session-zero scheduling, and trial session coordination
- Reputation & reviews — post-campaign ratings and reviews for both DMs and players to build trust in the matching ecosystem
- Pay-the-DM model — marketplace for professional/semi-professional DMs to offer paid sessions. DMs set their rates, players book and pay through DndMaster. Platform takes a transaction fee. Leverages DndMaster's campaign data as a trust signal (verified session history, player reviews, campaign quality metrics). Competes with StartPlaying.games but with built-in campaign intelligence as a differentiator. Creates a new revenue stream (transaction fees) alongside subscriptions and aligns incentives — paid DMs are the highest-retention users and most motivated to maintain detailed campaign knowledge.

## Training & Events
- DM training events
- Player training events

## Encounter & Creature Management
- Encounter building
- Prepared encounters
- Encounter management
- Creature references and selection for encounters

## Character Sheets
- Character sheet management — direct D&D Beyond competitor territory

## Entity Enrichment
- Entity photos — DM can upload custom photos for entities
- Player character image — player can upload an image for their character, displayed on the character's entity page
- Campaign image — DM can upload an image for the campaign, displayed on the campaign landing page
- AI-generated entity images — system generates images for entities based on their existing facts and descriptions when no custom photo is provided

## AI Image Generation
- NPC portraits — generate character portraits from entity facts (race, class, appearance descriptions, personality traits) accumulated across sessions
- Location art — generate scene illustrations from location descriptions and events that occurred there
- Session scene illustrations — generate key moment artwork from session highlights (battle scenes, dramatic reveals, emotional moments)
- Battle maps — AI-generated tactical maps from encounter descriptions
- Item illustrations — generate images for notable magic items, artifacts, and treasures based on their described properties
- Campaign cover art — generate thematic campaign artwork from overall campaign tone, themes, and key imagery
- Token generation — create VTT-ready character/NPC tokens from portraits for use in Roll20, Foundry, etc.
- Art style consistency — maintain consistent art style across all generated images within a campaign (user-selected style presets)
- Integration vs build decision — evaluate whether to integrate with existing AI art APIs (CharGen, Midjourney, DALL-E, Stable Diffusion) or build in-house generation pipeline. CharGen already has TTRPG-specific models and a Discord bot with session features — potential integration partner or convergence competitor

## Visual Campaign Experience
- Interactive entity graph (click-and-explore node graph)
- Campaign timeline (dual-axis: real-world sessions × in-game days)
- Location hierarchy visualization
- NPC network (faction webs, allegiances, hidden connections)
- Hook tracker (active/stale/resolved plot threads)

## DM Co-Pilot Suite
- Session prep assistant (surface unresolved hooks, forgotten NPCs, dangling threads)
- NPC/creature workshop
- DM craft coaching
- Encounter design
- Player behavior simulation
- DM session notes generator

## Inquiry & Recall Expansion
- TTRPG rules query engine — scoped and rate-limited

## Platform Expansion
- System-agnostic expansion (Pathfinder, Call of Cthulhu, Shadowrun) — urgency elevated: Saga20 already supports 5 systems live, LoreKeeper.ai supports 6. Competitive pressure to ship multi-system before category norms calcify. Pathfinder and Call of Cthulhu as priority targets. [UPDATED 2026-04-05: founder confirmed data + competitive intelligence]
- Public campaign viewer for content creators
- Developer API / ecosystem play — Archivist has already shipped a public REST API, creating an integration ecosystem moat. Evaluate whether a DndMaster API enables third-party tools, VTT plugins, and community extensions that deepen platform lock-in. [UPDATED 2026-04-05: founder confirmed data + competitive intelligence]

## Support Admin (Internal) Tooling
- Campaign search and lookup
- Ingestion job status and error log viewer
- Reingest trigger for failed or corrected sessions
- Campaign knowledge base rollback
- Audit log viewer for DM edits and actions
- Role assignment assistance for customers
- Billing adjustments

## Player Experience
- Player tools menu — expandable, parallel to DM tools
- Player messaging system — session scheduling surveys, availability management, upcoming session reminders, DM-to-player and player-to-player messaging
- Timeline view — chronological event navigation, scroll through history, click events to navigate
- Campaign-level "story so far" summary for new players or observers
- Native audio capture — in-system capture as fallback to Discord/Meet plugins
- Observer role — read-only campaign access without player privileges

## DM Tools
- "Plan your next session" — structured session prep workflow accessible from DM campaign landing

## Roles & Permissions
- Co-DM role — shared DM permissions and multi-DM campaign support
- Multi-DM campaigns — multiple DMs managing a single campaign

## Security & Account
- Multi-factor authentication (MFA) — additional account security layer

## Artifact Enrichment
- In-game date for artifacts — track both real-world origin date and in-game timeline date per artifact

## VTT & External Integrations
- Foundry VTT integration — Archivist has shipped this and World Anvil has a plugin. Highest-priority integration gap. Foundry users are power DMs who align with DndMaster's target persona. [UPDATED 2026-04-05: founder confirmed data + competitive intelligence]
- D&D Beyond character import — import character data as an onboarding hook. No competitor has D&D Beyond integration. Deferred from Phase 1 scope. [UPDATED 2026-04-05: founder confirmed data + competitive intelligence]

## Onboarding Enhancements
- DM narration backfill path (zero-doc onboarding) — DM provides verbal narration about past campaign lore; system captures it as a transcript and processes it through the standard ingestion pipeline. No typing or documentation required. Extends mid-campaign onboarding to DMs with zero written artifacts. **Validated by founder (Leonard) 2026-04-05.** [UPDATED 2026-04-05: founder confirmed data + competitive intelligence]

## Pricing & Architecture Strategy
- Flat RAG free/cheap tier — offer a free or low-cost tier running flat RAG (no knowledge graph) as an on-ramp. Users get session recaps and basic NL query; paid tier unlocks full graph RAG with provenance, temporal awareness, and DM-secret filtering. Re-ingestion required on upgrade. See full analysis: `wermad_output/strategy/flat-rag-free-tier-strategy.md` [ADDED 2026-04-06: founder idea]

## Competitive & Market Intelligence
- Competitive monitoring quarterly cadence — systematic quarterly review of competitor landscape including feature changes, pricing shifts, new entrants, and threat reassessment. First scan (2026-04-05) identified 5 previously untracked competitors; ongoing monitoring prevents similar blind spots. [UPDATED 2026-04-05: founder confirmed data + competitive intelligence]
- Side-by-side depth demo — interactive or video comparison showing DndMaster's structured knowledge (provenance, temporal awareness, GM-secret filtering) vs. competitor flat summaries. Priority comparison target: Saga20 auto-wiki and Campaign Graph. Demonstrates the depth gap that surface-feature comparisons miss. [UPDATED 2026-04-05: founder confirmed data + competitive intelligence]
