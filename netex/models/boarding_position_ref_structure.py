from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_boarding_position_ref_structure_type import (
    NameOfClassBoardingPositionRefStructureType,
)
from .stop_place_space_ref_structure import StopPlaceSpaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BoardingPositionRefStructure(StopPlaceSpaceRefStructure):
    """
    Type for reference to a BOARDING POSITION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BoardingPositionRefStructure
    """

    name_of_ref_class: NameOfClassBoardingPositionRefStructureType = field(
        default=NameOfClassBoardingPositionRefStructureType.BOARDING_POSITION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
