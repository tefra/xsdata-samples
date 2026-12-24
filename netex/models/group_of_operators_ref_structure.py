from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_operators_ref_structure_type import (
    NameOfClassGroupOfOperatorsRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfOperatorsRefStructure(GroupOfEntitiesRefStructure):
    name_of_ref_class: NameOfClassGroupOfOperatorsRefStructureType = field(
        default=NameOfClassGroupOfOperatorsRefStructureType.GROUP_OF_OPERATORS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
