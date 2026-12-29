from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassJourneyTimingRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    JourneyTiming.
    """

    DATED_PASSING_TIME = "DatedPassingTime"
    DEFAULT_DEAD_RUN_RUN_TIME = "DefaultDeadRunRunTime"
    DEFAULT_SERVICE_JOURNEY_RUN_TIME = "DefaultServiceJourneyRunTime"
    ESTIMATED_PASSING_TIME = "EstimatedPassingTime"
    HEADWAY = "Headway"
    INTERCHANGE_RULE_TIMING = "InterchangeRuleTiming"
    JOURNEY_HEADWAY = "JourneyHeadway"
    JOURNEY_LAYOVER = "JourneyLayover"
    JOURNEY_PATTERN_HEADWAY = "JourneyPatternHeadway"
    JOURNEY_PATTERN_LAYOVER = "JourneyPatternLayover"
    JOURNEY_PATTERN_RUN_TIME = "JourneyPatternRunTime"
    JOURNEY_PATTERN_WAIT_TIME = "JourneyPatternWaitTime"
    JOURNEY_RUN_TIME = "JourneyRunTime"
    JOURNEY_WAIT_TIME = "JourneyWaitTime"
    OBSERVED_PASSING_TIME = "ObservedPassingTime"
    PASSENGER_AT_STOP_TIME = "PassengerAtStopTime"
    TARGET_PASSING_TIME = "TargetPassingTime"
    TIMETABLED_PASSING_TIME = "TimetabledPassingTime"
    TURNAROUND_TIME_LIMIT_TIME = "TurnaroundTimeLimitTime"
    VEHICLE_JOURNEY_HEADWAY = "VehicleJourneyHeadway"
    VEHICLE_JOURNEY_LAYOVER = "VehicleJourneyLayover"
    VEHICLE_JOURNEY_RUN_TIME = "VehicleJourneyRunTime"
    VEHICLE_JOURNEY_WAIT_TIME = "VehicleJourneyWaitTime"
    VEHICLE_TYPE_PREFERENCE = "VehicleTypePreference"
