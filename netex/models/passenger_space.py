from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_space_version_structure import PassengerSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpace(PassengerSpaceVersionStructure):
    """
    A specialisation of DECK SPACE defining an area within a VEHICLE (i.e.
    bus, boat, coach, car) or TRAIN ELEMENT for use by passengers. +v2.0.

    Attributes:
        id: Identifier of PASSENGER SPACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
