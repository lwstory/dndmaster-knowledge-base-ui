---
title: "Product Brief: DndMaster"
status: "complete"
created: "2026-03-28"
updated: "2026-03-28T20:00:00Z"
inputs:
  - "bmad_output/brainstorming/brainstorming-session-2026-03-26-001.md"
  - "bmad_output/business-model-canvas.md"
  - "docs/v3-neo4j-architecture.md"
  - "docs/chunk-storage-implementation.md"
  - "docs/benchmark-results/comparison-analysis.md"
---

# Product Brief: DndMaster

## Executive Summary

DndMaster is an AI-first campaign knowledge platform for tabletop RPG game masters. Upload your session transcripts, DM notes, lore documents, maps, and handouts — DndMaster's multi-lens AI extraction engine structures everything into a living knowledge graph. Every NPC, location, plot hook, and timeline event becomes queryable, connected, and always up to date. No note-taker required. No digging through scattered files. Your entire campaign is at your fingertips — just ask.

The TTRPG market is $2.3B and growing at 12% annually, with 50M+ active players worldwide. Existing tools fall into two camps: manual wikis that demand hours of data entry (World Anvil, Kanka), and shallow AI tools that produce flat session summaries without persistent knowledge (Archivist, SessionKeeper). No product combines automated ingestion with graph-native knowledge — fact-level provenance, DM-secret visibility filtering, and temporal awareness. DndMaster fills that gap with a working proof of concept already validated across two live campaigns, 60+ evidence sources, 1,600+ structured facts, and 2,900+ provenance links.

## The Problem

A typical D&D campaign runs biweekly, 2-4 hours per session, for months or years. Details compound — NPCs, promises, plot threads, locations, items, relationships — and memories fade between sessions. 29% of DMs spend 3+ hours prepping for a 4-hour game, and most of that prep time goes to reconstructing continuity from prior sessions, not creating new content.

Today, DMs cope with one of three bad options:

1. **Designate a note-taker** — someone at the table sacrifices their play experience to scribble notes ("I think I'm the worst note taking DM ever. We had a 3hr session and I wrote 14 words.")
2. **Build a wiki** — trade one burden for another. Hours of manual data entry per session, and players don't even look at it. ("My players don't care to look at it." "The UI should not require hours of videos to navigate.")
3. **Wing it** — and watch continuity erode as forgotten NPCs reappear inconsistently and plot threads go nowhere

AI transcription tools (Archivist, SessionKeeper) generate flat recaps, but can't answer "what does the party know about the Red Circlet?" or track that an NPC's stated motivation was revealed as a lie three sessions later. They solve the note-taking problem but not the knowledge problem.

The real competitor isn't another tool — it's the DM's own memory, a Google Doc, and hope. **DMs are drowning in their own campaign lore, and nothing on the market actually solves the knowledge problem.**

## The Solution

DndMaster is a centralized campaign hub where every artifact a DM produces — transcripts, handwritten notes, OneNote exports, PDFs, maps, encounter spreadsheets, lore handouts — goes in one place. AI extraction is the default path, not an optional toggle. Upload anything, and the system's domain-specific lens agents automatically extract NPCs, locations, plot hooks, timeline events, inventory, lore, and DM secrets into a structured knowledge graph.

The DM's job shifts from data entry to curation: approve new proper nouns, correct misattributions, inject authoritative facts. The system does the heavy lifting; the DM stays in control.

The payoff arrives at session prep. The DM sits down to plan the next session and the system already knows everything — every dangling hook, every NPC relationship, every promise the party made. Ask it anything. Get evidence-cited answers grounded in your own campaign materials, not hallucinated suggestions.

Players benefit too. Instead of pestering the DM with "who was that NPC?" or showing up cold, they query the campaign directly — filtered to what their character actually knows. No spoilers. No friction. No more "wait, what happened last session?"

## What Makes This Different

**Three capabilities no competitor combines:**

1. **Zero-effort ingestion** — any artifact format (transcripts, docs, PDFs, photos of handwritten notes, spreadsheets, maps) is automatically processed. The DM uploads; the AI structures. Campaign-specific vocabulary is learned over time — the system surfaces new proper nouns for DM approval, building a canonical dictionary that gets more accurate with every session.

2. **Graph-native knowledge** — facts stored with typed relationships, evidence provenance (which source, which chunk), temporal lifecycle (active/superseded/contested), and DM-secret visibility filtering at the fact level. This isn't a pile of documents — it's a queryable knowledge graph where every fact traces back to its source. The system knows that Devrone's stated loyalty was revealed as a lie in Session 31 — and can tell you when, how, and who was there.

3. **DM-secret visibility filtering** — fact-level access control with an in-game reveal lifecycle. DM sees everything. Players see only what their characters know. Secrets stay secret until revealed in-session, then automatically become visible. No competitor has this — and without it, DMs will never share campaign access with players.

**Defensible moat:** Campaign data gravity increases with every session ingested. A campaign with 50+ sessions of structured knowledge, entity resolution, and accumulated canonical name mappings is effectively impossible to migrate. The product gets stickier the longer you use it.

## Who This Serves

**Primary: The DM (buyer and power user)**
DMs are the tool-buyers in TTRPG. They invest in books, minis, maps, and software. DndMaster's value proposition is direct: stop managing campaign knowledge manually, start asking your campaign anything. Homebrew DMs (no source material to fall back on) feel this pain most acutely. Published module DMs diverge from the module within sessions and face the same continuity problem.

**Secondary: Players (accessed through the DM)**
Players join because their DM set it up. They get real value: query the campaign for anything their character knows — who was that NPC from session 3, how many nat 20s did I roll, what spells have I used, who's carrying which item, what hooks are still unresolved, what races live where in the world. Auto-generated session recaps arrive before each game. The core player pitch: **stop asking your DM — just ask DndMaster.** DM secrets stay hidden until revealed in-game.

**Marketing note:** Three distinct entry points exist — the DM (campaign management), the designated note-taker (liberation from the burden), and the player (self-service recall). Marketing strategy should address all three with distinct messaging.

## Business Model

| Element | Detail |
|---------|--------|
| **Onboarding** | $50 one-time setup fee (covers initial artifact backfill ingestion; may scale with volume) |
| **DM subscription** | $20/mo base (full access: upload, ingest, query, DM tools) |
| **Player subscription** | $5-10/mo per player (inquiry, recaps, filtered knowledge) |
| **Table incentive** | DM cost decreases as players join: -$5 at 2 players, -$5 more at 4, -$5 more at 6 |
| **Billing unit** | Per campaign |

Total table ARPU increases as DM cost decreases — aligned incentives for whole-table adoption. Competitor benchmarks: Archivist $10-60/mo, SessionKeeper $4-25/mo, World Anvil $7+/mo.

**Consideration:** The $50 onboarding fee creates a conversion barrier before the user has seen product value. This is an intentional quality signal, but the pricing may need adjustment based on early conversion data. Legacy campaigns with years of existing artifacts may warrant a premium backfill tier.

## Success Criteria

| Metric | 3 Months | 6 Months | 12 Months |
|--------|----------|----------|-----------|
| **Paying campaigns** | 100 | 500 | 1,500 |
| **Retention signal** | Campaigns active past 10 sessions | Monthly cohort retention >70% | Referral-sourced campaigns >20% of new activations |

**Future metric:** DM prep time reduction (before/after study) — high-value marketing data once user base is established.

Heavy marketing investment at launch, targeting D&D Discord communities, Reddit (r/DnD, r/DMAcademy), and TTRPG content creators.

## Scope

**MVP (launch):** Upload transcripts and artifacts, AI multi-lens extraction into knowledge graph, natural language inquiry with evidence-cited answers, DM-secret visibility filtering, session drill-down, DM fact correction and injection, canonical name approval, multi-tenant campaigns, group management, web application (responsive).

**Post-launch fast follows:** Interactive visual entity graph, campaign timeline, session prep co-pilot, Discord bot capture, Google Meet extension, hook tracker, NPC network visualization.

**Explicitly out:** Data export/portability, Zoom plugin, character journals, non-TTRPG verticals, structured query builder UI.

## Risks & Considerations

| Risk | Severity | Mitigation |
|------|----------|------------|
| **LLM inference cost per session** — 11 lenses at scale may challenge unit economics | High | Tiered model selection (Opus extract, Sonnet inquiry), progressive enrichment, lens count optimization |
| **Transcription accuracy** — fantasy vocabulary, accents, shared mics cause systematic errors | High | Canonical name approval workflow, campaign-specific dictionary that improves over time |
| **WotC/D&D Beyond platform risk** — 13M+ accounts, could bundle AI notes | Medium | Speed to market, graph-native depth they can't replicate quickly |
| **Anti-AI segment** — World Anvil community explicitly anti-AI | Medium | Target AI-comfortable DMs (18-35, 46% of players), don't try to convert skeptics |
| **Retention cliff** — value compounds over sessions, churn before 10 sessions means users leave before the moat | Medium | Optimize onboarding for fast time-to-value, especially for DMs backfilling existing campaigns |
| **$50 onboarding barrier** — unusual for SaaS, may suppress trial conversion | Medium | Monitor conversion data, adjust pricing model based on early results |

## Vision

Year one: DndMaster is the default way D&D DMs manage campaign knowledge. Year two: expand to all TTRPG systems (Pathfinder, Call of Cthulhu, Shadowrun) — the graph architecture is system-agnostic by design, with no D&D-specific assumptions baked in. Year three: the DM Co-Pilot suite (session prep, encounter design, NPC workshop, player behavior prediction) makes DndMaster the platform where campaigns are *run*, not just recorded. Content creators use public campaign viewers as audience engagement tools, creating an organic marketing flywheel.

The long game: every TTRPG table has a DndMaster campaign. The knowledge graph becomes the canonical record of the story being told.

## Team

Two technical co-founders. Both can ship code. Founder 1 (Leonard) covers marketing and product; Founder 2 brings sales strength. Target: MVP launch in 1-2 months, heavy marketing push at launch.
