from __future__ import annotations

from dataclasses import dataclass, field

from .deck_space_version_structure import DeckSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckSpace(DeckSpaceVersionStructure):
    """
    An area within a VEHICLE (i.e. bus, boat, coach, car) or TRAIN ELEMENT
    delimiting a particular use such as seating, WC, bar, gangway, etc.

    May be specialised, e.g. as PASSENGER SPACE; may contain other spaces.
    Different types of space may overlap. +v2.0.

    Attributes:
        id: Identifier of DECK SPACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
