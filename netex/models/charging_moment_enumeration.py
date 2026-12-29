from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ChargingMomentEnumeration(StrEnum):
    """
    Allowed values for ChargingMomentType. +v1.1.

    Attributes:
        BEFORE_TRAVEL:
        ON_START_OF_TRAVEL:
        BEFORE_END_OF_TRAVEL:
        BEFORE_TRAVEL_THEN_ADJUST_AT_END_OF_TRAVEL: +v1.2.2
        ON_START_THEN_ADJUST_AT_END_OF_TRAVEL:
        ON_STAR_THEN_ADJUST_AT_END_OF_FARE_DAY: DEPRECATED TYPO. -v1.2.2
        ON_START_THEN_ADJUST_AT_END_OF_FARE_DAY: +v1.2.2
        ON_START_THEN_ADJUST_AT_END_OF_CHARGE_PERIOD:
        AT_END_OF_TRAVEL:
        AT_END_OF_FARE_DAY:
        AT_END_OF_CHARGE_PERIOD:
        FREE:
        ANY_TIME:
        OTHER:
    """

    BEFORE_TRAVEL = "beforeTravel"
    ON_START_OF_TRAVEL = "onStartOfTravel"
    BEFORE_END_OF_TRAVEL = "beforeEndOfTravel"
    BEFORE_TRAVEL_THEN_ADJUST_AT_END_OF_TRAVEL = (
        "beforeTravelThenAdjustAtEndOfTravel"
    )
    ON_START_THEN_ADJUST_AT_END_OF_TRAVEL = "onStartThenAdjustAtEndOfTravel"
    ON_STAR_THEN_ADJUST_AT_END_OF_FARE_DAY = "onStarThenAdjustAtEndOfFareDay"
    ON_START_THEN_ADJUST_AT_END_OF_FARE_DAY = "onStartThenAdjustAtEndOfFareDay"
    ON_START_THEN_ADJUST_AT_END_OF_CHARGE_PERIOD = (
        "onStartThenAdjustAtEndOfChargePeriod"
    )
    AT_END_OF_TRAVEL = "atEndOfTravel"
    AT_END_OF_FARE_DAY = "atEndOfFareDay"
    AT_END_OF_CHARGE_PERIOD = "atEndOfChargePeriod"
    FREE = "free"
    ANY_TIME = "anyTime"
    OTHER = "other"
