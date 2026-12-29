from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_stop_place_ref_structure_type import (
    NameOfClassStopPlaceRefStructureType,
)
from .site_ref_structure import SiteRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceRefStructure(SiteRefStructure):
    """
    Type for a reference to a STOP PLACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            StopPlaceRefStructure
    """

    name_of_ref_class: NameOfClassStopPlaceRefStructureType = field(
        default=NameOfClassStopPlaceRefStructureType.STOP_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
