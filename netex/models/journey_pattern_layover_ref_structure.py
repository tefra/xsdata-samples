from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_journey_pattern_layover_ref_structure_type import (
    NameOfClassJourneyPatternLayoverRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternLayoverRefStructure(JourneyTimingRefStructure):
    name_of_ref_class: NameOfClassJourneyPatternLayoverRefStructureType = field(
        default=NameOfClassJourneyPatternLayoverRefStructureType.JOURNEY_PATTERN_LAYOVER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
