from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPassingTimeRefStructureType(StrEnum):
    DATED_PASSING_TIME = "DatedPassingTime"
    ESTIMATED_PASSING_TIME = "EstimatedPassingTime"
    OBSERVED_PASSING_TIME = "ObservedPassingTime"
    PASSENGER_AT_STOP_TIME = "PassengerAtStopTime"
    TARGET_PASSING_TIME = "TargetPassingTime"
    TIMETABLED_PASSING_TIME = "TimetabledPassingTime"
