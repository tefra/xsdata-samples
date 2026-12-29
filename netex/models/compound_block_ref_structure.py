from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_compound_block_ref_structure_type import (
    NameOfClassCompoundBlockRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CompoundBlockRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a COMPOUND BLOCK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CompoundBlockRefStructure
    """

    name_of_ref_class: NameOfClassCompoundBlockRefStructureType = field(
        default=NameOfClassCompoundBlockRefStructureType.COMPOUND_BLOCK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
