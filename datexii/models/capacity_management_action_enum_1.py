from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


class CapacityManagementActionEnum1(StrEnum):
    ADDITIONAL_PARKING_BAN = "additionalParkingBan"
    ALTERED_SIGNAL_PHASING = "alteredSignalPhasing"
    ALTERNATED_SIGNALISED_TRAFFIC = "alternatedSignalisedTraffic"
    CLOSED_ENTRY = "closedEntry"
    CLOSED_EXIT = "closedExit"
    CLOSED_LANES = "closedLanes"
    MODIFIED_CYCLE_LENGTH = "modifiedCycleLength"
    MODIFIED_GREEN_PERIOD = "modifiedGreenPeriod"
    ONE_DIRECTION_TRAFFIC = "oneDirectionTraffic"
    ONE_DIRECTION_TRAFFIC_REVERSED = "oneDirectionTrafficReversed"
    OPENED_EXTRA_LANE = "openedExtraLane"
    REDUCING_LOCAL_ACCESS = "reducingLocalAccess"
    SYNCHRONIZED_TRAFFIC_SIGNALS = "synchronizedTrafficSignals"
    OTHER = "other"
    EXTENDED = "_extended"
