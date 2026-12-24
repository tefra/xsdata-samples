from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.impact import Impact

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ImpactKind:
    capacity_reduced: bool | None = field(
        default=None,
        metadata={
            "name": "capacityReduced",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    impact_detail: Impact | None = field(
        default=None,
        metadata={
            "name": "impactDetail",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    impact_kind_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_impactKindExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
