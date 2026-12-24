from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_assignment_ref_structure_type import (
    NameOfClassAssignmentRefStructureType,
)
from .notice_assignment_ref_structure import NoticeAssignmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesNoticeAssignmentRefStructure(NoticeAssignmentRefStructure):
    name_of_ref_class: NameOfClassAssignmentRefStructureType = field(
        default=NameOfClassAssignmentRefStructureType.SALES_NOTICE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
