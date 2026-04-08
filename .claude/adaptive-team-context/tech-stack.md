# Tech Stack

## Backend (Existing — dndmaster-brainmap-apps)

- **Language:** C# / .NET 10
- **API:** ASP.NET Core REST API
- **Database:** Neo4j 5 (graph DB) — campaign-per-database isolation
- **Message Queue:** RabbitMQ 3
- **Cache:** Redis 7
- **MCP Server:** Python (FastAPI/Starlette) — bridges Neo4j for Claude Code
- **LLM:** Claude (primary), OpenAI (secondary) — multi-provider architecture
- **Auth:** JWT-based (issuer: DndMaster)
- **Containerization:** Docker Compose

## Frontend (This Project — To Be Built)

- **Stack:** TBD — to be decided during architecture/UX phase
- **Type:** SPA (Single Page Application) — the paid user application
- **Separate from:** Marketing site SPA, Admin dashboard SPA
- **Real-time:** Inquiry responses stream in real-time; ingestion progress updates

## Infrastructure

- **Ingestion:** 11 lens workers (pc, npc, location, lore, hook, timeline, inventory, dm-secrets, pc-moments, knowledge-boundary, party-status)
- **Inquiry:** Dedicated inquiry worker with conversation TTL
- **File Storage:** Local filesystem mount (`/tmp/dndmaster-files`)

## Knowledge Graph Schema (Neo4j)

- **Node types:** Entity, Domain, Evidence, Fact, Chunk
- **Structural edges:** HAS_FACT, FROM_SOURCE, CATEGORIZED_AS, KNOWN_BY, SUPERSEDES, DERIVED_FROM, HAS_CHUNK, CONTESTS
- **Semantic edges:** contains, connects_to, allied_with, hostile_to, member_of, originated_from
- **8 Domains:** PCs, NPCs, Locations, Lore, Hooks, Timeline, Inventory, DM-Notes
- **Fact lifecycle:** active, superseded, contested
- **Visibility:** DM-secret filtering at fact level with reveal lifecycle
