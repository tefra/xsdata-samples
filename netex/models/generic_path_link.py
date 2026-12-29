from __future__ import annotations

from dataclasses import dataclass, field

from .generic_path_link_version_structure import (
    GenericPathLinkVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericPathLink(GenericPathLinkVersionStructure):
    """
    A link between any two places that represents a step in a possible
    route for pedestrians, cyclists or other out of vehicle passengers .

    Note: a place may be fixed PLACE, that is STOP PLACEs, ACCESS SPACE or
    QUAY, BOARDING POSITION, POINTs OF INTEREST etc or PATH JUNCTIONs, or a
    place within a DECK, e.g. DECK, SPACE, DECK ENTRANCE, DECK PATH
    JUNCTION etc.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
