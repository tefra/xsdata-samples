from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_meeting_point_service_ref_structure_type import (
    NameOfClassMeetingPointServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MeetingPointServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an MEETING POINT SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MeetingPointServiceRefStructure
    """

    name_of_ref_class: NameOfClassMeetingPointServiceRefStructureType = field(
        default=NameOfClassMeetingPointServiceRefStructureType.MEETING_POINT_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
