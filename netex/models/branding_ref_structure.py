from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_branding_ref_structure_type import (
    NameOfClassBrandingRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BrandingRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a BRANDING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BrandingRefStructure
    """

    name_of_ref_class: NameOfClassBrandingRefStructureType = field(
        default=NameOfClassBrandingRefStructureType.BRANDING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
