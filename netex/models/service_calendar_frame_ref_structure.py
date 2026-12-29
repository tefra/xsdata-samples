from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_service_calendar_frame_ref_structure_type import (
    NameOfClassServiceCalendarFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceCalendarFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a SERVICE CALENDAR FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceCalendarFrameRefStructure
    """

    name_of_ref_class: NameOfClassServiceCalendarFrameRefStructureType = field(
        default=NameOfClassServiceCalendarFrameRefStructureType.SERVICE_CALENDAR_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
