from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_responsibility_set_ref_structure_type import (
    NameOfClassResponsibilitySetRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilitySetRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a RESPONSIBILITY SET.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ResponsibilitySetRefStructure
    """

    name_of_ref_class: NameOfClassResponsibilitySetRefStructureType = field(
        default=NameOfClassResponsibilitySetRefStructureType.RESPONSIBILITY_SET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
