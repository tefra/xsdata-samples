from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_logical_display_ref_structure_type import (
    NameOfClassLogicalDisplayRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LogicalDisplayRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a LOGICAL DISPLAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LogicalDisplayRefStructure
    """

    name_of_ref_class: NameOfClassLogicalDisplayRefStructureType = field(
        default=NameOfClassLogicalDisplayRefStructureType.LOGICAL_DISPLAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
