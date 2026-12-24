from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_stop_places_ref_structure_type import (
    NameOfClassGroupOfStopPlacesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfStopPlacesRefStructure(GroupOfEntitiesRefStructure):
    name_of_ref_class: NameOfClassGroupOfStopPlacesRefStructureType = field(
        default=NameOfClassGroupOfStopPlacesRefStructureType.GROUP_OF_STOP_PLACES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
