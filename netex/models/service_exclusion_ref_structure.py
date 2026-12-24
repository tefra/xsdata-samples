from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_service_exclusion_ref_structure_type import (
    NameOfClassServiceExclusionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceExclusionRefStructure(AssignmentRefStructure):
    name_of_ref_class: NameOfClassServiceExclusionRefStructureType = field(
        default=NameOfClassServiceExclusionRefStructureType.SERVICE_EXCLUSION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
