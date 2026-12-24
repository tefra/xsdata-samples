from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.associated_facility_2 import AssociatedFacility2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class AssociatedParking2(AssociatedFacility2):
    class Meta:
        name = "AssociatedParking"

    car_parking_capacity: int | None = field(
        default=None,
        metadata={
            "name": "carParkingCapacity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    truck_parking_capacity: int | None = field(
        default=None,
        metadata={
            "name": "truckParkingCapacity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    bike_parking_capacity: int | None = field(
        default=None,
        metadata={
            "name": "bikeParkingCapacity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    associated_parking_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_associatedParkingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
