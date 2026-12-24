from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_heading_sign_ref_structure_type import (
    NameOfClassHeadingSignRefStructureType,
)
from .place_equipment_ref_structure import PlaceEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HeadingSignRefStructure(PlaceEquipmentRefStructure):
    name_of_ref_class: NameOfClassHeadingSignRefStructureType = field(
        default=NameOfClassHeadingSignRefStructureType.HEADING_SIGN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
