from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_luggage_allowance_ref_structure_type import (
    NameOfClassLuggageAllowanceRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageAllowanceRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a LUGGAGE ALLOWANCE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LuggageAllowanceRefStructure
    """

    name_of_ref_class: NameOfClassLuggageAllowanceRefStructureType = field(
        default=NameOfClassLuggageAllowanceRefStructureType.LUGGAGE_ALLOWANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
