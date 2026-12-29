from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_driver_schedule_frame_ref_structure_type import (
    NameOfClassDriverScheduleFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DriverScheduleFrameRefStructure(VersionFrameRefStructure):
    """
    Type for Reference to a DRIVER SCHEDULE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DriverScheduleFrameRefStructure
    """

    name_of_ref_class: NameOfClassDriverScheduleFrameRefStructureType = field(
        default=NameOfClassDriverScheduleFrameRefStructureType.DRIVER_SCHEDULE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
