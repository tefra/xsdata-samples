from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_parking_value_structure import TypeOfParkingValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfParking(TypeOfParkingValueStructure):
    """
    A classification for a PARKING. +v1.2.2.

    Attributes:
        id: Identifier of TYPE OF PARKING.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
