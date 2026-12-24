from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.capacity_management_measure import (
    CapacityManagementMeasure,
)
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class CapacityManagement:
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    capacity_management_measure: list[CapacityManagementMeasure] = field(
        default_factory=list,
        metadata={
            "name": "capacityManagementMeasure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "min_occurs": 1,
        },
    )
