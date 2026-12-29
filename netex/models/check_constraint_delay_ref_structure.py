from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_check_constraint_delay_ref_structure_type import (
    NameOfClassCheckConstraintDelayRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CheckConstraintDelayRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a CHECK CONSTRAINT DELAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CheckConstraintDelayRefStructure
    """

    name_of_ref_class: NameOfClassCheckConstraintDelayRefStructureType = field(
        default=NameOfClassCheckConstraintDelayRefStructureType.CHECK_CONSTRAINT_DELAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
