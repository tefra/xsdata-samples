from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_station_status_2 import (
    EnergyInfrastructureStationStatus2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_status_2 import FacilityStatus2
from datexii.models.service_type_2 import ServiceType2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureSiteStatus2(FacilityStatus2):
    class Meta:
        name = "EnergyInfrastructureSiteStatus"

    available_car_parking_places: int | None = field(
        default=None,
        metadata={
            "name": "availableCarParkingPlaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    available_truck_parking_places: int | None = field(
        default=None,
        metadata={
            "name": "availableTruckParkingPlaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_infrastructure_station_status: list[
        EnergyInfrastructureStationStatus2
    ] = field(
        default_factory=list,
        metadata={
            "name": "energyInfrastructureStationStatus",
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
    energy_infrastructure_site_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureSiteStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
