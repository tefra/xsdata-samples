from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_car_model_profile_ref_structure_type import (
    NameOfClassCarModelProfileRefStructureType,
)
from .vehicle_model_profile_ref_structure import (
    VehicleModelProfileRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CarModelProfileRefStructure(VehicleModelProfileRefStructure):
    """
    Type for a reference to a CAR MODEL PROFILE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CarModelProfileRefStructure
    """

    name_of_ref_class: NameOfClassCarModelProfileRefStructureType = field(
        default=NameOfClassCarModelProfileRefStructureType.CAR_MODEL_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
