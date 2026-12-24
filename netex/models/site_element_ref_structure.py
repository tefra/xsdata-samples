from __future__ import annotations

from dataclasses import dataclass, field

from .addressable_place_ref_structure import AddressablePlaceRefStructure
from .name_of_class_site_element_ref_structure_type import (
    NameOfClassSiteElementRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteElementRefStructure(AddressablePlaceRefStructure):
    name_of_ref_class: NameOfClassSiteElementRefStructureType | None = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
