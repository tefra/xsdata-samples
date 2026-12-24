from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_target_passing_time_ref_structure_type import (
    NameOfClassTargetPassingTimeRefStructureType,
)
from .passing_time_ref_structure import PassingTimeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TargetPassingTimeRefStructure(PassingTimeRefStructure):
    name_of_ref_class: NameOfClassTargetPassingTimeRefStructureType = field(
        default=NameOfClassTargetPassingTimeRefStructureType.TARGET_PASSING_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
