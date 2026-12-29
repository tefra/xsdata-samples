from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_level_in_structure_ref_structure_type import (
    NameOfClassLevelInStructureRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LevelInStructureRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a LEVEL IN STRUCTURE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LevelInStructureRefStructure
    """

    name_of_ref_class: NameOfClassLevelInStructureRefStructureType = field(
        default=NameOfClassLevelInStructureRefStructureType.LEVEL_IN_STRUCTURE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
