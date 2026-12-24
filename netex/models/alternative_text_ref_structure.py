from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_alternative_text_ref_structure_type import (
    NameOfClassAlternativeTextRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AlternativeTextRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassAlternativeTextRefStructureType = field(
        default=NameOfClassAlternativeTextRefStructureType.ALTERNATIVE_TEXT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
