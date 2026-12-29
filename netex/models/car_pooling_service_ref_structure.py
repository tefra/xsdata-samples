from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_car_pooling_service_ref_structure_type import (
    NameOfClassCarPoolingServiceRefStructureType,
)
from .vehicle_pooling_service_ref_structure import (
    VehiclePoolingServiceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CarPoolingServiceRefStructure(VehiclePoolingServiceRefStructure):
    """
    Type for a reference to an CAR POOLING SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CarPoolingServiceRefStructure
    """

    name_of_ref_class: NameOfClassCarPoolingServiceRefStructureType = field(
        default=NameOfClassCarPoolingServiceRefStructureType.CAR_POOLING_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
