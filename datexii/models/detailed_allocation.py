from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.route_allocation import RouteAllocation

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class DetailedAllocation(RouteAllocation):
    condition: Condition1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        }
    )
    detailed_allocation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_detailedAllocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
