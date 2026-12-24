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
    name_of_ref_class: NameOfClassChauffeuredVehicleServiceRefStructureType = field(
        default=NameOfClassChauffeuredVehicleServiceRefStructureType.CHAUFFEURED_VEHICLE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
