from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_cycle_model_profile_ref_structure_type import (
    NameOfClassCycleModelProfileRefStructureType,
)
from .vehicle_model_profile_ref_structure import (
    VehicleModelProfileRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CycleModelProfileRefStructure(VehicleModelProfileRefStructure):
    """
    Type for a reference to a CYCLE MODEL PROFILE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CycleModelProfileRefStructure
    """

    name_of_ref_class: NameOfClassCycleModelProfileRefStructureType = field(
        default=NameOfClassCycleModelProfileRefStructureType.CYCLE_MODEL_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
