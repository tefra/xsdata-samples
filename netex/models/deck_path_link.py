from __future__ import annotations

from dataclasses import dataclass, field

from .deck_path_link_version_structure import DeckPathLinkVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathLink(DeckPathLinkVersionStructure):
    """
    A link within a DECK PLAN that represents a step in a possible route
    for pedestrians, wheelchair users or other out-of-vehicle passengers.
    +V2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
