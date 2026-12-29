from __future__ import annotations

from dataclasses import dataclass, field

from .parking_passenger_entrance_version_structure import (
    ParkingPassengerEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPassengerEntrance(ParkingPassengerEntranceVersionStructure):
    """
    Designated Passenger ENTRANCE within a PARKING.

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
