from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_turnaround_time_limit_time_ref_structure_type import (
    NameOfClassTurnaroundTimeLimitTimeRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TurnaroundTimeLimitTimeRefStructure(JourneyTimingRefStructure):
    name_of_ref_class: NameOfClassTurnaroundTimeLimitTimeRefStructureType = field(
        default=NameOfClassTurnaroundTimeLimitTimeRefStructureType.TURNAROUND_TIME_LIMIT_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
