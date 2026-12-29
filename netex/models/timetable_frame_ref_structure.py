from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_timetable_frame_ref_structure_type import (
    NameOfClassTimetableFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimetableFrameRefStructure(VersionFrameRefStructure):
    """
    Type for Reference to a TIMETABLE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimetableFrameRefStructure
    """

    name_of_ref_class: NameOfClassTimetableFrameRefStructureType = field(
        default=NameOfClassTimetableFrameRefStructureType.TIMETABLE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
