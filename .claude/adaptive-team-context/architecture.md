# Architecture

## System Overview

DndMaster is an AI-first campaign knowledge platform. Three separate SPAs:

1. **Marketing site** — public-facing, SEO-optimized
2. **User application** (THIS PROJECT) — paid product for DMs and players
3. **Admin dashboard** — internal operations

## User Application Architecture

### Core Experience Flow

1. User logs in → selects campaign (if multiple)
2. Campaign landing shows last session summary + pending tasks + inquiry chat
3. Sidebar navigation: domain-level entity browsing (PCs, NPCs, Locations, Lore, Hooks, Timeline, Inventory)
4. Entity pages: universal template with narrative write-up, relationships, contextual inquiry
5. Inquiry chat: natural language questions, evidence-cited answers, character-scoped visibility

### Data Architecture

- **Campaign isolation:** Database-per-campaign in Neo4j
- **Pre-computed content:** Entity write-ups cached at ingestion time — no LLM calls on page load
- **Real-time streaming:** Inquiry responses stream via the backend
- **Provenance:** Every fact traces to source evidence (chunk-level)

### Roles & Visibility

| Role | Access |
|------|--------|
| DM (Owner) | Everything — all facts, DM secrets, management tools |
| Player | Character-scoped knowledge only — no spoilers |
| Observer | Read-only, party-level visibility |

### Tenant Model

- Per-campaign, per-user billing
- DM creates campaign, invites players
- Players join via email invite with character assignment

## Patterns

- Entity types organized under domains/lenses for browsing
- Location hierarchy: region → city → district → building
- Canonical name resolution: aliases → single canonical entity
- Temporal awareness: facts can be superseded or contested over time
