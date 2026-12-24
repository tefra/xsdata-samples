from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_time_demand_type_assignment_ref_structure_type import (
    NameOfClassTimeDemandTypeAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandTypeAssignmentRefStructure(AssignmentRefStructure):
    name_of_ref_class: NameOfClassTimeDemandTypeAssignmentRefStructureType = field(
        default=NameOfClassTimeDemandTypeAssignmentRefStructureType.TIME_DEMAND_TYPE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
