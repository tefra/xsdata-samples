from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_schedule_frame_ref_structure_type import (
    NameOfClassVehicleScheduleFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleScheduleFrameRefStructure(VersionFrameRefStructure):
    """
    Type for Reference to a VEHICLE SCHEDULE FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleScheduleFrameRefStructure
    """

    name_of_ref_class: NameOfClassVehicleScheduleFrameRefStructureType = field(
        default=NameOfClassVehicleScheduleFrameRefStructureType.VEHICLE_SCHEDULE_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
