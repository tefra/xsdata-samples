from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_replacing_ref_structure_type import (
    NameOfClassReplacingRefStructureType,
)
from .reselling_ref_structure import ResellingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReplacingRefStructure(ResellingRefStructure):
    """
    Type for Reference to a REPLACING USAGE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ReplacingRefStructure
    """

    name_of_ref_class: NameOfClassReplacingRefStructureType = field(
        default=NameOfClassReplacingRefStructureType.REPLACING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
