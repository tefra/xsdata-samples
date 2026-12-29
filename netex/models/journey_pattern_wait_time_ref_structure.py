from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_journey_timing_ref_structure_type import (
    NameOfClassJourneyTimingRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternWaitTimeRefStructure(JourneyTimingRefStructure):
    """
    Type for a reference to a JOURNEY PATTERN WAIT TIME.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassJourneyTimingRefStructureType = field(
        default=NameOfClassJourneyTimingRefStructureType.JOURNEY_PATTERN_WAIT_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
