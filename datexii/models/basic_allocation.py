from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_2 import Condition2
from datexii.models.extension_type import ExtensionType
from datexii.models.route_allocation import RouteAllocation

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class BasicAllocation(RouteAllocation):
    condition: Condition2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        }
    )
    basic_allocation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_basicAllocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
