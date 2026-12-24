from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.duration_value_1 import DurationValue1
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_status_1 import FacilityStatus1
from datexii.models.refill_point_status_enum_3 import RefillPointStatusEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class RefillPointStatus1(FacilityStatus1):
    class Meta:
        name = "RefillPointStatus"

    status: RefillPointStatusEnum3 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        }
    )
    units_in_stock: float | None = field(
        default=None,
        metadata={
            "name": "unitsInStock",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    waiting_time: DurationValue1 | None = field(
        default=None,
        metadata={
            "name": "waitingTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    refill_point_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_refillPointStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
