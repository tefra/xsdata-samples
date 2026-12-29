from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_occupancy_view_ref_structure_type import (
    NameOfClassOccupancyViewRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OccupancyViewRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to an OCCUPANCY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OccupancyViewRefStructure
    """

    name_of_ref_class: NameOfClassOccupancyViewRefStructureType = field(
        default=NameOfClassOccupancyViewRefStructureType.OCCUPANCY_VIEW,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
