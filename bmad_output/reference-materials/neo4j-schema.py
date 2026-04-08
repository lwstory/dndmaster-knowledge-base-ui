"""Neo4j schema: constraints, indexes, and seed data."""

from dnd_mcp.db import execute_write, execute_read


# -- Constraints --

CONSTRAINTS = [
    # Name uniqueness (application-level dedup)
    "CREATE CONSTRAINT entity_name IF NOT EXISTS FOR (e:Entity) REQUIRE e.name IS UNIQUE",
    "CREATE CONSTRAINT domain_name IF NOT EXISTS FOR (d:Domain) REQUIRE d.name IS UNIQUE",
    "CREATE CONSTRAINT evidence_name IF NOT EXISTS FOR (e:Evidence) REQUIRE e.name IS UNIQUE",
    # GUID uniqueness (stable identity)
    "CREATE CONSTRAINT entity_id_unique IF NOT EXISTS FOR (e:Entity) REQUIRE e.id IS UNIQUE",
    "CREATE CONSTRAINT fact_id_unique IF NOT EXISTS FOR (f:Fact) REQUIRE f.id IS UNIQUE",
    "CREATE CONSTRAINT evidence_id_unique IF NOT EXISTS FOR (ev:Evidence) REQUIRE ev.id IS UNIQUE",
    "CREATE CONSTRAINT chunk_id_unique IF NOT EXISTS FOR (c:Chunk) REQUIRE c.id IS UNIQUE",
    "CREATE CONSTRAINT domain_id_unique IF NOT EXISTS FOR (d:Domain) REQUIRE d.id IS UNIQUE",
]

# -- Indexes --

INDEXES = [
    # Entity lookup
    "CREATE INDEX entity_lens IF NOT EXISTS FOR (e:Entity) ON (e.lens)",
    "CREATE INDEX entity_aliases IF NOT EXISTS FOR (e:Entity) ON (e.aliases)",
    # Fact node
    "CREATE INDEX fact_status IF NOT EXISTS FOR (f:Fact) ON (f.status)",
    # HAS_FACT edge — classification metadata
    "CREATE INDEX has_fact_lens IF NOT EXISTS FOR ()-[r:HAS_FACT]-() ON (r.lens)",
    "CREATE INDEX has_fact_origin IF NOT EXISTS FOR ()-[r:HAS_FACT]-() ON (r.origin)",
    "CREATE INDEX has_fact_domain IF NOT EXISTS FOR ()-[r:HAS_FACT]-() ON (r.domain)",
    "CREATE INDEX has_fact_subdomain IF NOT EXISTS FOR ()-[r:HAS_FACT]-() ON (r.subdomain)",
    # Evidence lookup
    "CREATE INDEX evidence_source_type IF NOT EXISTS FOR (e:Evidence) ON (e.source_type)",
    "CREATE INDEX evidence_date IF NOT EXISTS FOR (e:Evidence) ON (e.date)",
    # RELATES_TO edge type for filtered traversal
    "CREATE INDEX rel_type IF NOT EXISTS FOR ()-[r:RELATES_TO]-() ON (r.type)",
]

# Full-text indexes must be created separately because they use different syntax
# and need the standard-folding analyzer for diacritic folding
FULLTEXT_INDEXES = [
    {
        "name": "entity_search",
        "create": (
            "CREATE FULLTEXT INDEX entity_search IF NOT EXISTS "
            "FOR (e:Entity) ON EACH [e.name, e.description] "
            "OPTIONS { indexConfig: { `fulltext.analyzer`: 'standard-folding' } }"
        ),
    },
    {
        "name": "fact_search",
        "create": (
            "CREATE FULLTEXT INDEX fact_search IF NOT EXISTS "
            "FOR (f:Fact) ON EACH [f.fact] "
            "OPTIONS { indexConfig: { `fulltext.analyzer`: 'standard-folding' } }"
        ),
    },
]


def apply_schema(campaign: str | None = None):
    """Apply all constraints and indexes."""
    for stmt in CONSTRAINTS:
        execute_write(stmt, campaign=campaign)
    for stmt in INDEXES:
        execute_write(stmt, campaign=campaign)

    # Full-text indexes: check if they exist with the right config
    existing = execute_read("SHOW INDEXES", campaign=campaign)
    existing_names = {idx.get("name") for idx in existing}

    for ft_idx in FULLTEXT_INDEXES:
        if ft_idx["name"] not in existing_names:
            execute_write(ft_idx["create"], campaign=campaign)
        # If it exists, we don't recreate (would need DROP + CREATE
        # to change analyzer -- that's a migration step, not schema apply)


def verify_schema(campaign: str | None = None) -> dict:
    """Return current constraints and indexes."""
    constraints = execute_read("SHOW CONSTRAINTS", campaign=campaign)
    indexes = execute_read("SHOW INDEXES", campaign=campaign)
    return {
        "constraints": len(constraints),
        "indexes": len(indexes),
        "constraint_names": [c.get("name", "?") for c in constraints],
        "index_names": [i.get("name", "?") for i in indexes],
    }


def upgrade_fulltext_indexes():
    """Drop and recreate full-text indexes with standard-folding analyzer.

    This is a one-time migration step. The standard-folding analyzer handles
    case insensitivity and diacritic folding, which is critical for names
    like 'Ehrrün Faltrad'.

    Safe to run multiple times -- checks existence before dropping.
    """
    # Drop old indexes (may have different names or config)
    for old_name in ["entity_search", "fact_text", "fact_search"]:
        try:
            execute_write(f"DROP INDEX {old_name} IF EXISTS")
        except Exception:
            pass  # Index may not exist

    # Create with standard-folding
    for ft_idx in FULLTEXT_INDEXES:
        execute_write(ft_idx["create"])
