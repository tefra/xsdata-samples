from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_time_demand_type_ref_structure_type import (
    NameOfClassTypeOfTimeDemandTypeRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfTimeDemandTypeRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF TIME DEMAND TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfTimeDemandTypeRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfTimeDemandTypeRefStructureType = field(
        default=NameOfClassTypeOfTimeDemandTypeRefStructureType.TYPE_OF_TIME_DEMAND_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
