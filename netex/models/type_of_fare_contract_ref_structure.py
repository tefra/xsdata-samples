from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_fare_contract_ref_structure_type import (
    NameOfClassTypeOfFareContractRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareContractRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfFareContractRefStructureType = field(
        default=NameOfClassTypeOfFareContractRefStructureType.TYPE_OF_FARE_CONTRACT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
