from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_branding_ref_structure_type import (
    NameOfClassBrandingRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BrandingRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassBrandingRefStructureType = field(
        default=NameOfClassBrandingRefStructureType.BRANDING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
