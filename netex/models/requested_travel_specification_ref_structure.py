from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_requested_travel_specification_ref_structure_type import (
    NameOfClassRequestedTravelSpecificationRefStructureType,
)
from .travel_specification_ref_structure import TravelSpecificationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RequestedTravelSpecificationRefStructure(
    TravelSpecificationRefStructure
):
    """
    Type for Reference to a REQUESTED TRAVEL SPECIFICATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RequestedTravelSpecificationRefStructure
    """

    name_of_ref_class: NameOfClassRequestedTravelSpecificationRefStructureType = field(
        default=NameOfClassRequestedTravelSpecificationRefStructureType.REQUESTED_TRAVEL_SPECIFICATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
