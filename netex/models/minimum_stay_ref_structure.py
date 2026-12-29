from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_minimum_stay_ref_structure_type import (
    NameOfClassMinimumStayRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MinimumStayRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a MINIMUM STAY PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MinimumStayRefStructure
    """

    name_of_ref_class: NameOfClassMinimumStayRefStructureType = field(
        default=NameOfClassMinimumStayRefStructureType.MINIMUM_STAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
