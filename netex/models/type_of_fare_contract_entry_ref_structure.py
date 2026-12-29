from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_fare_contract_entry_ref_structure_type import (
    NameOfClassTypeOfFareContractEntryRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareContractEntryRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF FARE CONTRACT ENTRY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFareContractEntryRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFareContractEntryRefStructureType = field(
        default=NameOfClassTypeOfFareContractEntryRefStructureType.TYPE_OF_FARE_CONTRACT_ENTRY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
