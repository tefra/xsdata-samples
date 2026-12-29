from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_offered_travel_specification_ref_structure_type import (
    NameOfClassOfferedTravelSpecificationRefStructureType,
)
from .travel_specification_ref_structure import TravelSpecificationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OfferedTravelSpecificationRefStructure(TravelSpecificationRefStructure):
    """
    Type for Reference to an OFFERED TRAVEL SPECIFICATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OfferedTravelSpecificationRefStructure
    """

    name_of_ref_class: NameOfClassOfferedTravelSpecificationRefStructureType = field(
        default=NameOfClassOfferedTravelSpecificationRefStructureType.OFFERED_TRAVEL_SPECIFICATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
