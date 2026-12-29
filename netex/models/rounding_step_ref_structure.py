from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rounding_step_ref_structure_type import (
    NameOfClassRoundingStepRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoundingStepRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a ROUNDING STEP.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RoundingStepRefStructure
    """

    name_of_ref_class: NameOfClassRoundingStepRefStructureType = field(
        default=NameOfClassRoundingStepRefStructureType.ROUNDING_STEP,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
