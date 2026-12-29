from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_entities_ref_structure_type import (
    NameOfClassGroupOfEntitiesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfLinkSequencesRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a GROUP OF LINK SEQUENCEs.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassGroupOfEntitiesRefStructureType = field(
        default=NameOfClassGroupOfEntitiesRefStructureType.GROUP_OF_LINK_SEQUENCES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
