from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_submode_ref_structure_type import (
    NameOfClassSubmodeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SubmodeRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a SUBMODE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SubmodeRefStructure
    """

    name_of_ref_class: NameOfClassSubmodeRefStructureType = field(
        default=NameOfClassSubmodeRefStructureType.SUBMODE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
