from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_mode_of_operation_value_structure import (
    AlternativeModeOfOperationValueStructure,
)
from .vehicle_sharing_type_enumeration import VehicleSharingTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingModeOfOperationValueStructure(
    AlternativeModeOfOperationValueStructure
):
    """
    Type for a VEHICLE SHARING MODE OF OPERATION.

    Attributes:
        vehicle_sharing_type: Allowed values for VEHICLE SHARING MODE.OF
            OPERATION.
    """

    class Meta:
        name = "VehicleSharingModeOfOperation_ValueStructure"

    vehicle_sharing_type: VehicleSharingTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "VehicleSharingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
