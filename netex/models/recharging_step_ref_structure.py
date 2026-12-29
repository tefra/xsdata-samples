from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_recharging_step_ref_structure_type import (
    NameOfClassRechargingStepRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStepRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a RECHARGING STEP.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RechargingStepRefStructure
    """

    name_of_ref_class: NameOfClassRechargingStepRefStructureType = field(
        default=NameOfClassRechargingStepRefStructureType.RECHARGING_STEP,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
