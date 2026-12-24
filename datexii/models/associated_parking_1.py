from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.associated_facility_1 import AssociatedFacility1
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class AssociatedParking1(AssociatedFacility1):
    class Meta:
        name = "AssociatedParking"

    car_parking_capacity: int | None = field(
        default=None,
        metadata={
            "name": "carParkingCapacity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    truck_parking_capacity: int | None = field(
        default=None,
        metadata={
            "name": "truckParkingCapacity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    bike_parking_capacity: int | None = field(
        default=None,
        metadata={
            "name": "bikeParkingCapacity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    associated_parking_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_associatedParkingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
