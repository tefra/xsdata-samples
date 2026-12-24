from __future__ import annotations

from dataclasses import dataclass, field

from .deck_path_junction_version_structure import (
    DeckPathJunctionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathJunction(DeckPathJunctionVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
