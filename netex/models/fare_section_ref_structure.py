from __future__ import annotations

from dataclasses import dataclass, field

from .general_section_ref_structure import GeneralSectionRefStructure
from .name_of_class_fare_section_ref_structure_type import (
    NameOfClassFareSectionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareSectionRefStructure(GeneralSectionRefStructure):
    name_of_ref_class: NameOfClassFareSectionRefStructureType = field(
        default=NameOfClassFareSectionRefStructureType.FARE_SECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
