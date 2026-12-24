from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_at_stop_time_ref_structure_type import (
    NameOfClassPassengerAtStopTimeRefStructureType,
)
from .passing_time_ref_structure import PassingTimeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerAtStopTimeRefStructure(PassingTimeRefStructure):
    name_of_ref_class: NameOfClassPassengerAtStopTimeRefStructureType = field(
        default=NameOfClassPassengerAtStopTimeRefStructureType.PASSENGER_AT_STOP_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
