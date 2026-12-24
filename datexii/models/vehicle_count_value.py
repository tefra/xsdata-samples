from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class VehicleCountValue(DataValue):
    vehicle_count: int = field(
        metadata={
            "name": "vehicleCount",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    vehicle_count_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleCountValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
