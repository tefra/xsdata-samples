from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_rental_mode_of_operation_value_structure import (
    VehicleRentalModeOfOperationValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleRental(VehicleRentalModeOfOperationValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
