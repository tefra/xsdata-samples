from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_scheduled_stop_point_ref_structure_type import (
    NameOfClassFareScheduledStopPointRefStructureType,
)
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareScheduledStopPointRefStructure(ScheduledStopPointRefStructure):
    """
    Type for a reference to a FARE SCHEDULED STOP POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareScheduledStopPointRefStructure
    """

    name_of_ref_class: NameOfClassFareScheduledStopPointRefStructureType = field(
        default=NameOfClassFareScheduledStopPointRefStructureType.FARE_SCHEDULED_STOP_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
