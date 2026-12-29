from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_block_part_ref_structure_type import (
    NameOfClassBlockPartRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BlockPartRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a BLOCK PART.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BlockPartRefStructure
    """

    name_of_ref_class: NameOfClassBlockPartRefStructureType = field(
        default=NameOfClassBlockPartRefStructureType.BLOCK_PART,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
