from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_responsibility_set_ref_structure_type import (
    NameOfClassResponsibilitySetRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilitySetRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassResponsibilitySetRefStructureType = field(
        default=NameOfClassResponsibilitySetRefStructureType.RESPONSIBILITY_SET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
