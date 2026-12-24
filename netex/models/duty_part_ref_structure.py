from __future__ import annotations

from dataclasses import dataclass, field

from .accountable_element_ref_structure import AccountableElementRefStructure
from .name_of_class_duty_part_ref_structure_type import (
    NameOfClassDutyPartRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DutyPartRefStructure(AccountableElementRefStructure):
    name_of_ref_class: NameOfClassDutyPartRefStructureType = field(
        default=NameOfClassDutyPartRefStructureType.DUTY_PART,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
