from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_mode_of_operation_value_structure import (
    AlternativeModeOfOperationValueStructure,
)
from .vehicle_rental_type_enumeration import VehicleRentalTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleRentalModeOfOperationValueStructure(
    AlternativeModeOfOperationValueStructure
):
    """
    Type for a VEHICLE RENTAL MODE OF OPERATION.

    Attributes:
        vehicle_rental_type: Allowed values for VEHICLE RENTAL MODE.OF
            OPERATION.
    """

    class Meta:
        name = "VehicleRentalModeOfOperation_ValueStructure"

    vehicle_rental_type: VehicleRentalTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "VehicleRentalType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
