from __future__ import annotations

from dataclasses import dataclass, field

from .common_vehicle_service_ref_structure import (
    CommonVehicleServiceRefStructure,
)
from .name_of_class_vehicle_sharing_service_ref_structure_type import (
    NameOfClassVehicleSharingServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingServiceRefStructure(CommonVehicleServiceRefStructure):
    """
    Type for a reference to an VEHICLE SHARING SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleSharingServiceRefStructure
    """

    name_of_ref_class: NameOfClassVehicleSharingServiceRefStructureType = field(
        default=NameOfClassVehicleSharingServiceRefStructureType.VEHICLE_SHARING_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
