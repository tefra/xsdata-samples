from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_destination_display_ref_structure_type import (
    NameOfClassDestinationDisplayRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DestinationDisplayRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a DESTINATION DISPLAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DestinationDisplayRefStructure
    """

    name_of_ref_class: NameOfClassDestinationDisplayRefStructureType = field(
        default=NameOfClassDestinationDisplayRefStructureType.DESTINATION_DISPLAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
