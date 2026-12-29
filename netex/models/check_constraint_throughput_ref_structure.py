from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_check_constraint_throughput_ref_structure_type import (
    NameOfClassCheckConstraintThroughputRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CheckConstraintThroughputRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a CHECK CONSTRAINT THROUGHPUT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CheckConstraintThroughputRefStructure
    """

    name_of_ref_class: NameOfClassCheckConstraintThroughputRefStructureType = field(
        default=NameOfClassCheckConstraintThroughputRefStructureType.CHECK_CONSTRAINT_THROUGHPUT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
