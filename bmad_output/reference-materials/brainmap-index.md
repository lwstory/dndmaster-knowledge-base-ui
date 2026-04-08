# DndNotes — Brain Map

This is a hierarchical knowledge base for managing D&D campaign information. It is designed for AI agents to navigate efficiently with minimal context.

## How the Brain Map Works

- Every directory has an `_index.md` file that describes its contents and guides navigation
- Agents start here and drill down through index files to find the information they need
- Each layer provides progressively more detail — agents only load what's necessary
- Facts are **append-only with timestamps** — information is never deleted, only updated with new dated entries
- Every fact links back to its **evidence** (transcript, session notes, or direct DM input)
- DM secrets are stored separately in `BrainMap/DM-Notes/entity-secrets/`, never inline in entity files

## Campaigns

| Campaign | Status | Description |
|----------|--------|-------------|
| [Legends](Legends/_index.md) | Active | *To be described* |
| [Rifts](Rifts/_index.md) | Active | *To be described* |

## Key Directories

- [DM-Prep/](DM-Prep/_index.md) — Session planning and preparation notes (working documents, not canonical facts)


## Per-Campaign Structure

Each campaign has three top-level directories plus a hidden temp:
- `Evidence/` — Central intake for all source material. Contains `registry.md` for E-NNN tracking.
- `BrainMap/` — AI-maintained knowledge base: PCs, NPCs, Locations, Lore, Hooks, DM-Notes
- `GeneratedArtifacts/` — Pipeline outputs: confirmed session notes and exec summaries
- `.temp/` — Hidden working directory for pipeline intermediates (cleaned up after each run)

## Conventions

### Entity Files (NPCs, Locations, etc.)
- Start as a single `.md` file in the appropriate directory under `BrainMap/`
- Contain timestamped facts, player-known details, and evidence links
- **Promote to subdirectory** when complex (5+ session appearances or 200+ lines)
- Promoted entities get their own `_index.md` summarizing sub-files

### Index Files
- Named `_index.md` (underscore prefix sorts to top of listings)
- Contain: directory description, **annotated contents list**, and navigation guide
- Every item in the contents list must include a brief description — not just a filename or bare link
  - Entity entries (NPCs, Locations, etc.): 1-2 sentence description drawn from the entity's key facts
  - Session entries: 3-5 sentence summary covering key events, locations visited, and major developments
- Contents tables must include a **Keywords column** listing proper nouns (NPCs, locations, artifacts, factions) mentioned in each entity file for cross-reference routing
- Navigation guide includes keywords that should route an agent to that directory
- See `.claude/rules/index-files.md` for the full format specification

### Session Notes
- Each session has a companion `Session NN - Exec Summary.md` file alongside the full notes
- The executive summary contains the Quick Reference Summary — enough context to understand the session without loading full notes
- The `GeneratedArtifacts/Sessions/_index.md` contains even shorter 3-5 sentence routing summaries per session
- This creates three tiers: routing summary (index) → executive summary (.md file) → full notes

### Evidence Intake
- All source material (transcripts, OneNote files, agent conversation notes, DM input) enters through `[Campaign]/Evidence/`
- The `Evidence/registry.md` file maps E-NNN IDs to source files and tracks processing state: **Recognized** → **Ingesting** → **Ingested**
- Entity files cite source documents by human-readable name (e.g., `[Session 26 Notes]`, `[Starting Lore: The Grand War]`), NOT by E-NNN code

### DM Secrets
- Player-facing entity files reference secrets with: `See [BrainMap/DM-Notes/entity-secrets/name.md]`
- Full secret details live only in `BrainMap/DM-Notes/entity-secrets/`
