from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_scheduled_stop_point_ref_structure_type import (
    NameOfClassScheduledStopPointRefStructureType,
)
from .timing_point_ref_structure import TimingPointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ScheduledStopPointRefStructure(TimingPointRefStructure):
    """
    Type for a reference to a SCHEDULED STOP POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ScheduledStopPointRefStructure
    """

    name_of_ref_class: NameOfClassScheduledStopPointRefStructureType = field(
        default=NameOfClassScheduledStopPointRefStructureType.SCHEDULED_STOP_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
