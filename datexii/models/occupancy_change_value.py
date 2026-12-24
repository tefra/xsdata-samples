from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class OccupancyChangeValue(DataValue):
    occupancy_change: int = field(
        metadata={
            "name": "occupancyChange",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    occupancy_change_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_occupancyChangeValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
