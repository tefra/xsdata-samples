from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.compliance_option_enum_2 import ComplianceOptionEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.rerouting_advice_type_enum_2 import (
    ReroutingAdviceTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class RouteAllocation:
    route_proportion: float | None = field(
        default=None,
        metadata={
            "name": "routeProportion",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    rerouting_advice: list[ReroutingAdviceTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "reroutingAdvice",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    compliance_option_override: ComplianceOptionEnum2 | None = field(
        default=None,
        metadata={
            "name": "complianceOptionOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    route_effectivly_closed_for_allocation: bool | None = field(
        default=None,
        metadata={
            "name": "routeEffectivlyClosedForAllocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    route_allocation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_routeAllocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
