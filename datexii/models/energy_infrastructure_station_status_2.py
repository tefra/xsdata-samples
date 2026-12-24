from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_rate_update import EnergyRateUpdate
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_status_2 import FacilityStatus2
from datexii.models.refill_point_status_2 import RefillPointStatus2
from datexii.models.service_type_2 import ServiceType2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureStationStatus2(FacilityStatus2):
    class Meta:
        name = "EnergyInfrastructureStationStatus"

    is_available: bool | None = field(
        default=None,
        metadata={
            "name": "isAvailable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    limited_hydrogen_amount: bool | None = field(
        default=None,
        metadata={
            "name": "limitedHydrogenAmount",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    refill_point_status: list[RefillPointStatus2] = field(
        default_factory=list,
        metadata={
            "name": "refillPointStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    service_type: list[ServiceType2] = field(
        default_factory=list,
        metadata={
            "name": "serviceType",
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
    energy_infrastructure_station_status_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_energyInfrastructureStationStatusExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            },
        )
    )
