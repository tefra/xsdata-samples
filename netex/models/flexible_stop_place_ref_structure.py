from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_flexible_stop_place_ref_structure_type import (
    NameOfClassFlexibleStopPlaceRefStructureType,
)
from .place_ref_structure import PlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleStopPlaceRefStructure(PlaceRefStructure):
    """
    Type for a reference to a FLEXIBLE STOP PLACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FlexibleStopPlaceRefStructure
    """

    name_of_ref_class: NameOfClassFlexibleStopPlaceRefStructureType = field(
        default=NameOfClassFlexibleStopPlaceRefStructureType.FLEXIBLE_STOP_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
