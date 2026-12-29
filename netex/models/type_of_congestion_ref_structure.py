from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_congestion_ref_structure_type import (
    NameOfClassTypeOfCongestionRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfCongestionRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF CONGESTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfCongestionRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfCongestionRefStructureType = field(
        default=NameOfClassTypeOfCongestionRefStructureType.TYPE_OF_CONGESTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
