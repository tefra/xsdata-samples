from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_station_status_1 import (
    EnergyInfrastructureStationStatus1,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_status_1 import FacilityStatus1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureSiteStatus1(FacilityStatus1):
    class Meta:
        name = "EnergyInfrastructureSiteStatus"

    available_car_parking_places: int | None = field(
        default=None,
        metadata={
            "name": "availableCarParkingPlaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    available_truck_parking_places: int | None = field(
        default=None,
        metadata={
            "name": "availableTruckParkingPlaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_infrastructure_station_status: list[
        EnergyInfrastructureStationStatus1
    ] = field(
        default_factory=list,
        metadata={
            "name": "energyInfrastructureStationStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_infrastructure_site_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureSiteStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
