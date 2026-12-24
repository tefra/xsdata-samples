from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_journey_pattern_run_time_ref_structure_type import (
    NameOfClassJourneyPatternRunTimeRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternRunTimeRefStructure(JourneyTimingRefStructure):
    name_of_ref_class: NameOfClassJourneyPatternRunTimeRefStructureType = field(
        default=NameOfClassJourneyPatternRunTimeRefStructureType.JOURNEY_PATTERN_RUN_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
