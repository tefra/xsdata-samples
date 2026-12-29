from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_reselling_ref_structure_type import (
    NameOfClassResellingRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResellingRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a RESELLING USAGE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ResellingRefStructure
    """

    name_of_ref_class: NameOfClassResellingRefStructureType = field(
        default=NameOfClassResellingRefStructureType.RESELLING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
