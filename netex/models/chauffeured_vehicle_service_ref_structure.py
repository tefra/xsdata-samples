from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_chauffeured_vehicle_service_ref_structure_type import (
    NameOfClassChauffeuredVehicleServiceRefStructureType,
)
from .vehicle_pooling_service_ref_structure import (
    VehiclePoolingServiceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ChauffeuredVehicleServiceRefStructure(VehiclePoolingServiceRefStructure):
    """
    Type for a reference to an CHAUFFEURED VEHICLE SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ChauffeuredVehicleServiceRefStructure
    """

    name_of_ref_class: NameOfClassChauffeuredVehicleServiceRefStructureType = field(
        default=NameOfClassChauffeuredVehicleServiceRefStructureType.CHAUFFEURED_VEHICLE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
