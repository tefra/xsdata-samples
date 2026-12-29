from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_interchanging_ref_structure_type import (
    NameOfClassInterchangingRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InterchangingRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a INTERCHANGING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            InterchangingRefStructure
    """

    name_of_ref_class: NameOfClassInterchangingRefStructureType = field(
        default=NameOfClassInterchangingRefStructureType.INTERCHANGING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
