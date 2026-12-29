from __future__ import annotations

from dataclasses import dataclass, field

from .deck_version_structure import DeckVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Deck(DeckVersionStructure):
    """
    An area within a VEHICLE (i.e. bus, boat, coach, car, plane, etc.) or
    TRAIN ELEMENT made up of one or more DECK SPACEs.

    A subdivision of a DECK PLAN. +V2.0.

    Attributes:
        id: Identifier of VEHICLE EQUIPMENT PROFILE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
