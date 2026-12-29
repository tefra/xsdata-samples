from __future__ import annotations

from dataclasses import dataclass, field

from .fare_contract_entry_ref_structure import FareContractEntryRefStructure
from .name_of_class_travel_specification_ref_structure_type import (
    NameOfClassTravelSpecificationRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelSpecificationRefStructure(FareContractEntryRefStructure):
    """
    Type for Reference to a TRAVEL SPECIFICATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TravelSpecificationRefStructure
    """

    name_of_ref_class: NameOfClassTravelSpecificationRefStructureType = field(
        default=NameOfClassTravelSpecificationRefStructureType.TRAVEL_SPECIFICATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
