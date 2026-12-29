from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_version_ref_structure_type import (
    NameOfClassVersionRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VersionRefStructure(VersionOfObjectRefStructure):
    """
    Type for a VERSION reference.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VersionRefStructure
    """

    name_of_ref_class: NameOfClassVersionRefStructureType = field(
        default=NameOfClassVersionRefStructureType.VERSION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
