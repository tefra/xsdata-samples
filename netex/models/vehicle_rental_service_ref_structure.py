from __future__ import annotations

from dataclasses import dataclass, field

from .common_vehicle_service_ref_structure import (
    CommonVehicleServiceRefStructure,
)
from .name_of_class_vehicle_rental_service_ref_structure_type import (
    NameOfClassVehicleRentalServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleRentalServiceRefStructure(CommonVehicleServiceRefStructure):
    """
    Type for a reference to an VEHICLE RENTAL SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleRentalServiceRefStructure
    """

    name_of_ref_class: NameOfClassVehicleRentalServiceRefStructureType = field(
        default=NameOfClassVehicleRentalServiceRefStructureType.VEHICLE_RENTAL_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
