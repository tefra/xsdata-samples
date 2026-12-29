from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_ref_structure import EntranceRefStructure
from .name_of_class_stop_place_entrance_ref_structure_type import (
    NameOfClassStopPlaceEntranceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceEntranceRefStructure(EntranceRefStructure):
    """
    Type for reference to a STOP PLACE ENTRANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            StopPlaceEntranceRefStructure
    """

    name_of_ref_class: NameOfClassStopPlaceEntranceRefStructureType = field(
        default=NameOfClassStopPlaceEntranceRefStructureType.STOP_PLACE_ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
