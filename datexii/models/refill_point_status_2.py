from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.duration_value_2 import DurationValue2
from datexii.models.energy_rate_update import EnergyRateUpdate
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_status_2 import FacilityStatus2
from datexii.models.planned_refill_point_status import PlannedRefillPointStatus
from datexii.models.refill_point_status_enum_4 import RefillPointStatusEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class RefillPointStatus2(FacilityStatus2):
    class Meta:
        name = "RefillPointStatus"

    status: RefillPointStatusEnum4 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    units_in_stock: float | None = field(
        default=None,
        metadata={
            "name": "unitsInStock",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_rate_update: list[EnergyRateUpdate] = field(
        default_factory=list,
        metadata={
            "name": "energyRateUpdate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    waiting_time: DurationValue2 | None = field(
        default=None,
        metadata={
            "name": "waitingTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    planned_refill_point_status: list[PlannedRefillPointStatus] = field(
        default_factory=list,
        metadata={
            "name": "plannedRefillPointStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    refill_point_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_refillPointStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
