from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_check_constraint_ref_structure_type import (
    NameOfClassCheckConstraintRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CheckConstraintRefStructure(AssignmentRefStructure):
    name_of_ref_class: NameOfClassCheckConstraintRefStructureType = field(
        default=NameOfClassCheckConstraintRefStructureType.CHECK_CONSTRAINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
