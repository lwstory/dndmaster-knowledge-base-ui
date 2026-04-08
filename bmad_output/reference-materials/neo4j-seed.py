"""Seed a fresh Neo4j database with schema and domain nodes.

Usage:
    python -m dnd_mcp.seed                    # seed default campaign
    python -m dnd_mcp.seed --campaign test     # seed specific campaign DB
    python -m dnd_mcp.seed --reset             # wipe and re-seed
"""

import sys
from datetime import datetime, timezone

from dnd_mcp.db import execute_write, execute_read, close_drivers
from dnd_mcp.schema import apply_schema, verify_schema
from dnd_mcp.uuid_gen import new_id


# -- Domain nodes (one per non-cross-cutting lens) --
# PC-Moments is DEPRECATED — its content goes under PCs

DOMAINS = [
    {"name": "PCs", "description": "Player characters — backstory, development, combat, social, quotes, goals, relationships", "lens": "pc"},
    {"name": "NPCs", "description": "Named individuals the party interacts with — appearance, dialogue, status, relationships", "lens": "npc"},
    {"name": "Locations", "description": "Places and everything physically tied to them — geography, features, events, location-tied threats", "lens": "location"},
    {"name": "Lore", "description": "World-building — civilizations, history, religions, magic systems", "lens": "lore"},
    {"name": "Hooks", "description": "Plot arcs — overarches and subarches tracking narrative threads from introduction to resolution", "lens": "hook"},
    {"name": "Timeline", "description": "Game calendar — day tracking, travel log, story events, time of day", "lens": "timeline"},
    {"name": "Inventory", "description": "Party equipment, notable items, resource pools, purchase transactions", "lens": "inventory"},
    {"name": "DM-Notes", "description": "DM-only knowledge — unrevealed plot, hidden backstory, mechanical secrets", "lens": "dm-secrets"},
]

# -- Knowledge holder entities (for KNOWN_BY edges) --

KNOWLEDGE_HOLDERS = [
    {"name": "Party", "description": "The adventuring party — all PCs collectively"},
    {"name": "DM", "description": "Dungeon Master — omniscient knowledge holder"},
]


def seed_all(campaign: str | None = None):
    """Seed a fresh database with schema + domain nodes.

    Creates:
    - Constraints and indexes (GUID uniqueness, full-text search)
    - 8 Domain nodes with GUIDs
    - Party and DM knowledge holder entities with GUIDs
    """
    print(f"Seeding database{f' (campaign: {campaign})' if campaign else ''}...")

    print("Applying schema (constraints + indexes)...")
    apply_schema(campaign=campaign)
    info = verify_schema(campaign=campaign)
    print(f"  {info['constraints']} constraints, {info['indexes']} indexes")

    now = datetime.now(timezone.utc).isoformat()

    print(f"Creating {len(DOMAINS)} domain nodes...")
    for domain in DOMAINS:
        domain_id = new_id()
        execute_write(
            """
            MERGE (d:Domain {name: $name})
            ON CREATE SET d.id = $domain_id,
                          d.description = $description,
                          d.lens = $lens,
                          d.created = $now
            ON MATCH SET d.description = $description,
                         d.lens = $lens
            """,
            {"name": domain["name"], "domain_id": domain_id,
             "description": domain["description"], "lens": domain["lens"],
             "now": now},
            campaign=campaign,
        )

    print(f"Creating {len(KNOWLEDGE_HOLDERS)} knowledge holder entities...")
    for holder in KNOWLEDGE_HOLDERS:
        holder_id = new_id()
        execute_write(
            """
            MERGE (e:Entity {name: $name})
            ON CREATE SET e.id = $holder_id,
                          e.description = $description,
                          e.created = $now
            ON MATCH SET e.description = $description
            """,
            {"name": holder["name"], "holder_id": holder_id,
             "description": holder["description"], "now": now},
            campaign=campaign,
        )

    # Summary
    counts = execute_read(
        "MATCH (n) RETURN labels(n) AS labels, count(n) AS count ORDER BY count DESC",
        campaign=campaign,
    )
    print("\nSeed complete. Node counts:")
    for row in counts:
        print(f"  {row['labels']}: {row['count']}")


def reset_all(campaign: str | None = None):
    """Delete everything and re-seed."""
    print("Deleting all nodes and edges...")
    execute_write("MATCH (n) DETACH DELETE n", campaign=campaign)
    # Drop constraints and indexes to allow re-creation
    for constraint in execute_read("SHOW CONSTRAINTS", campaign=campaign):
        try:
            execute_write(f"DROP CONSTRAINT {constraint['name']} IF EXISTS", campaign=campaign)
        except Exception:
            pass
    for index in execute_read("SHOW INDEXES", campaign=campaign):
        name = index.get("name", "")
        if name.startswith(("entity_", "domain_", "evidence_", "fact_", "rel_", "has_fact_", "chunk_")):
            try:
                execute_write(f"DROP INDEX {name} IF EXISTS", campaign=campaign)
            except Exception:
                pass
    seed_all(campaign=campaign)


if __name__ == "__main__":
    campaign = None
    reset = False

    for arg in sys.argv[1:]:
        if arg == "--reset":
            reset = True
        elif arg.startswith("--campaign="):
            campaign = arg.split("=", 1)[1]
        elif sys.argv[sys.argv.index(arg) - 1] == "--campaign":
            campaign = arg

    if reset:
        reset_all(campaign=campaign)
    else:
        seed_all(campaign=campaign)

    close_drivers()
