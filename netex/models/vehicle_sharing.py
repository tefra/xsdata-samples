from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_sharing_mode_of_operation_value_structure import (
    VehicleSharingModeOfOperationValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharing(VehicleSharingModeOfOperationValueStructure):
    """
    Short term VEHICLE RENTAL where the vehicle can be taken from and
    parked at different places in the urban area, possibly without the
    constraint to bring back the vehicle to a specific location. +v1.2.2.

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
