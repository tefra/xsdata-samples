from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_step_limit_ref_structure_type import (
    NameOfClassStepLimitRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StepLimitRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a STEP LIMIT PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            StepLimitRefStructure
    """

    name_of_ref_class: NameOfClassStepLimitRefStructureType = field(
        default=NameOfClassStepLimitRefStructureType.STEP_LIMIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
