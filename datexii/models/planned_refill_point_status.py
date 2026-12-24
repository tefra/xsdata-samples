from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.refill_point_status_enum_4 import RefillPointStatusEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class PlannedRefillPointStatus:
    status: RefillPointStatusEnum4 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    overall_period: OverallPeriod = field(
        metadata={
            "name": "overallPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    planned_refill_point_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_plannedRefillPointStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
