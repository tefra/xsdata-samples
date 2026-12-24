from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_block_ref_structure_type import (
    NameOfClassBlockRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BlockRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassBlockRefStructureType = field(
        default=NameOfClassBlockRefStructureType.BLOCK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
