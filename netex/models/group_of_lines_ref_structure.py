from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_lines_ref_structure_type import (
    NameOfClassGroupOfLinesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfLinesRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a GROUP OF LINEs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfLinesRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfLinesRefStructureType = field(
        default=NameOfClassGroupOfLinesRefStructureType.GROUP_OF_LINES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
