from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BoardingPermissionEnumeration(StrEnum):
    """
    Allowed values or Boarding Permission Facility: UIC.
    """

    NORMAL = "normal"
    EARLY_BOARDING_POSSIBLE_BEFORE_DEPARTURE = (
        "earlyBoardingPossibleBeforeDeparture"
    )
    LATE_ALIGHTING_POSSIBLE_AFTER_ARRIVAL = "lateAlightingPossibleAfterArrival"
    OVERNIGHT_STAY_ONBOARD_ALLOWED = "overnightStayOnboardAllowed"
