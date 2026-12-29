from __future__ import annotations

from dataclasses import dataclass, field

from .other_deck_space_version_structure import OtherDeckSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDeckSpace(OtherDeckSpaceVersionStructure):
    """
    A specialisation of DECK SPACE defining an area within a VEHICLE (i.e.
    bus, boat, coach, car) or TRAIN ELEMENT for restricted use, such as a
    crew area. +v2.0.

    Attributes:
        id: Identifier of OTHER DECK SPACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
