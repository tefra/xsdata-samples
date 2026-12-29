from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_places_ref_structure_type import (
    NameOfClassGroupOfPlacesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfPlacesRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a GROUP OF PLACEs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfPlacesRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfPlacesRefStructureType = field(
        default=NameOfClassGroupOfPlacesRefStructureType.GROUP_OF_PLACES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
