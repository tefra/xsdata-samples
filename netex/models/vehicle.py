from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_version_structure import VehicleVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Vehicle(VehicleVersionStructure):
    """
    A public transport vehicle used for carrying passengers.

    Attributes:
        id: Identifier of VEHICLE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
