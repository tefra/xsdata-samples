from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPointInJourneyPatternRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PointInJourneyPattern.
    """

    FARE_POINT_IN_PATTERN = "FarePointInPattern"
    POINT_IN_JOURNEY_PATTERN = "PointInJourneyPattern"
    STOP_POINT_IN_JOURNEY_PATTERN = "StopPointInJourneyPattern"
    TIMING_POINT_IN_JOURNEY_PATTERN = "TimingPointInJourneyPattern"
    VEHICLE_MEETING_POINT_IN_PATH = "VehicleMeetingPointInPath"
