from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_journey_meeting_ref_structure_type import (
    NameOfClassJourneyMeetingRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyMeetingRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a JOURNEY MEETING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            JourneyMeetingRefStructure
    """

    name_of_ref_class: NameOfClassJourneyMeetingRefStructureType = field(
        default=NameOfClassJourneyMeetingRefStructureType.JOURNEY_MEETING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
