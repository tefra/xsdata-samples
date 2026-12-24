from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_month_validity_offset_ref_structure_type import (
    NameOfClassMonthValidityOffsetRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MonthValidityOffsetRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassMonthValidityOffsetRefStructureType = field(
        default=NameOfClassMonthValidityOffsetRefStructureType.MONTH_VALIDITY_OFFSET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
