from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_ref_structure import EntranceRefStructure
from .name_of_class_entrance_ref_structure_type import (
    NameOfClassEntranceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestEntranceRefStructure(EntranceRefStructure):
    """
    Type for reference to a POINT OF INTEREST ENTRANCE.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassEntranceRefStructureType = field(
        default=NameOfClassEntranceRefStructureType.POINT_OF_INTEREST_ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
