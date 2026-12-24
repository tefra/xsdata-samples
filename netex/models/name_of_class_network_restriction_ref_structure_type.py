from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassNetworkRestrictionRefStructureType(StrEnum):
    MEETING_RESTRICTION = "MeetingRestriction"
    OVERTAKING_POSSIBILITY = "OvertakingPossibility"
    RESTRICTED_MANOEUVRE = "RestrictedManoeuvre"
    VEHICLE_TYPE_AT_POINT = "VehicleTypeAtPoint"
