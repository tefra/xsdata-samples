from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.basic_data import BasicData
from datexii.models.extension_type import ExtensionType
from datexii.models.physical_quantity import PhysicalQuantity

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TimeProfiledPhysicalQuantity(PhysicalQuantity):
    basic_data: list[BasicData] = field(
        default_factory=list,
        metadata={
            "name": "basicData",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    time_profiled_physical_quantity_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_timeProfiledPhysicalQuantityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
