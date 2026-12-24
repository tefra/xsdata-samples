from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_sites_ref_structure_type import (
    NameOfClassGroupOfSitesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSitesRefStructure(GroupOfEntitiesRefStructure):
    name_of_ref_class: NameOfClassGroupOfSitesRefStructureType = field(
        default=NameOfClassGroupOfSitesRefStructureType.GROUP_OF_SITES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
