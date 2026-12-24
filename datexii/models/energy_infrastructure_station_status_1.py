from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_status_1 import FacilityStatus1
from datexii.models.refill_point_status_1 import RefillPointStatus1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureStationStatus1(FacilityStatus1):
    class Meta:
        name = "EnergyInfrastructureStationStatus"

    is_available: bool | None = field(
        default=None,
        metadata={
            "name": "isAvailable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    refill_point_status: list[RefillPointStatus1] = field(
        default_factory=list,
        metadata={
            "name": "refillPointStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_infrastructure_station_status_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_energyInfrastructureStationStatusExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            },
        )
    )
