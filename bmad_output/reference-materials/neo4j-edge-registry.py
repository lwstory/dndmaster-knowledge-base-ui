"""Advisory edge type registry for RELATES_TO relationships.

The registry provides soft enforcement: known types pass silently,
deprecated types are rejected with suggestions, unknown well-formed
types generate warnings but are allowed, and malformed types are rejected.

This file is the single source of truth for semantic edge types.
Structural edges (HAS_FACT, FROM_SOURCE, CATEGORIZED_AS, KNOWN_BY,
SUPERSEDES, DERIVED_FROM, HAS_CHUNK, CONTESTS) are NOT in this
registry -- they are fixed Neo4j relationship types.
"""

import re
from difflib import get_close_matches

from dnd_mcp import errors


# snake_case validation
_SNAKE_CASE = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$")


# --- Registry ---
# Keys: edge type name (snake_case)
# Values: dict with description, typical_source, typical_target

EDGE_TYPES: dict[str, dict] = {
    # --- Within-domain types only ---
    # Cross-domain discovery uses keywords in entity descriptions
    # and search_entities() at query time. No cross-domain edges.

    # Location lens (within Locations domain)
    "contains": {
        "description": "Parent-child containment (location > sublocation, hook > subhook, timeline > event)",
        "typical_source": ["location", "hook", "timeline"],
        "typical_target": ["location", "hook", "timeline"],
    },
    "connects_to": {
        "description": "Physical connection between locations (roads, portals, passages)",
        "typical_source": ["location"],
        "typical_target": ["location"],
    },
    # NPC lens (within NPCs domain)
    "allied_with": {
        "description": "Cooperative relationship between NPCs",
        "typical_source": ["npc"],
        "typical_target": ["npc"],
    },
    "hostile_to": {
        "description": "Antagonistic relationship between NPCs",
        "typical_source": ["npc"],
        "typical_target": ["npc"],
    },
    # Lore lens (within Lore domain)
    "member_of": {
        "description": "Entity belongs to a group, civilization, or organization (within Lore)",
        "typical_source": ["lore"],
        "typical_target": ["lore"],
    },
    "originated_from": {
        "description": "Entity traces its origin to another entity (within Lore)",
        "typical_source": ["lore"],
        "typical_target": ["lore"],
    },
}


# Deprecated types — these were cross-domain edge types removed in favor
# of keywords-only discovery. Also includes the old generic "involves".
DEPRECATED_TYPES: dict[str, list[str]] = {
    "involves": [],
    "appears_at": [],
    "located_at": [],
    "faction_member": [],
    "bond_with": [],
    "involved_in": [],
    "held_by": [],
    "acquired_at": [],
    "worshipped_in": [],
    "worships": [],
    "secret_of": [],
    "party_at": [],
    "party_includes": [],
    "temporal_record_of": [],
    "rolled_by": [],
    "spoken_by": [],
    "threatens": [],
    "concerns": [],
    "occurs_at": [],
    "requires": [],
    "reveals": [],
    "serves": [],
    "created_by": [],
    "advances": [],
    "blocks": [],
}


# -- Within-Domain Validation --
# All relationship edges must connect entities within the same domain.
# Maps edge type -> list of (source_lens, target_lens) tuples.
# None means "any lens". Only checked for types present in this table.
ALLOWED_CROSS_DOMAIN: dict[str, list[tuple[str | None, str | None]]] = {
    "contains": [(None, None)],  # Any -> Any (location, hook, timeline hierarchies)
    "connects_to": [("location", "location")],
    "allied_with": [("npc", "npc")],
    "hostile_to": [("npc", "npc")],
    "member_of": [("lore", "lore")],
    "originated_from": [("lore", "lore")],
}


def validate_edge_type(rel_type: str) -> dict | None:
    """Validate an edge type against the registry.

    Returns None if valid (known type).
    Returns an error dict if deprecated or malformed.
    Returns a warning dict (not an error) for unknown-but-well-formed types.
    """
    if rel_type in EDGE_TYPES:
        return None  # Known type, pass silently

    if rel_type in DEPRECATED_TYPES:
        replacements = DEPRECATED_TYPES[rel_type]
        if replacements:
            msg = (
                f"Edge type '{rel_type}' is deprecated. "
                f"Use one of: {', '.join(replacements)}"
            )
        else:
            msg = (
                f"Edge type '{rel_type}' is a removed cross-domain type. "
                f"Cross-domain discovery uses keywords in entity descriptions, "
                f"not relationship edges."
            )
        return errors.invalid_input(
            msg,
            deprecated_type=rel_type,
            suggested_replacements=replacements,
        )

    if not _SNAKE_CASE.match(rel_type):
        return errors.invalid_input(
            f"Edge type '{rel_type}' is malformed. Must be snake_case "
            f"(lowercase letters, digits, underscores).",
            malformed_type=rel_type,
        )

    # Unknown but well-formed -- advisory warning, not blocking
    known = list(EDGE_TYPES.keys())
    suggestions = get_close_matches(rel_type, known, n=3, cutoff=0.6)

    return {
        "warning": True,
        "code": "UNKNOWN_TYPE",
        "message": (
            f"Edge type '{rel_type}' is not in the registry. "
            f"It will be allowed, but verify this is intentional."
        ),
        "unknown_type": rel_type,
        "suggestions": suggestions,
    }


def validate_cross_domain(
    rel_type: str,
    source_lens: str | None,
    target_lens: str | None,
) -> dict | None:
    """Check if an edge type is allowed between entities of the given lenses.

    Returns None if allowed (or type not in cross-domain table).
    Returns an error dict if the (source_lens, target_lens) pair is not allowed.
    """
    if rel_type not in ALLOWED_CROSS_DOMAIN:
        return None  # Not in validation table, skip check

    allowed_pairs = ALLOWED_CROSS_DOMAIN[rel_type]
    for allowed_source, allowed_target in allowed_pairs:
        source_ok = allowed_source is None or source_lens == allowed_source
        target_ok = allowed_target is None or target_lens == allowed_target
        if source_ok and target_ok:
            return None

    return errors.invalid_input(
        f"Edge type '{rel_type}' is not allowed between "
        f"source lens '{source_lens}' and target lens '{target_lens}'. "
        f"Allowed pairs: {allowed_pairs}",
        rel_type=rel_type,
        source_lens=source_lens,
        target_lens=target_lens,
        allowed_pairs=[(s or "*", t or "*") for s, t in allowed_pairs],
    )


def list_edge_types(lens: str | None = None) -> dict:
    """List all registered edge types, optionally filtered by lens.

    Args:
        lens: If provided, only return types where this lens is a
              typical source or target.

    Returns:
        Dict with "types" list and "deprecated" list.
    """
    types = []
    for name, info in EDGE_TYPES.items():
        if lens and lens not in info.get("typical_source", []) + info.get("typical_target", []):
            continue
        types.append({
            "type": name,
            "description": info["description"],
            "typical_source": info.get("typical_source", []),
            "typical_target": info.get("typical_target", []),
        })

    deprecated = [
        {"type": name, "replacements": replacements}
        for name, replacements in DEPRECATED_TYPES.items()
    ]

    return {"types": types, "deprecated": deprecated}
