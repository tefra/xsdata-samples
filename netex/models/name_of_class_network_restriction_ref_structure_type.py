from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassNetworkRestrictionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    NetworkRestriction.
    """

    MEETING_RESTRICTION = "MeetingRestriction"
    OVERTAKING_POSSIBILITY = "OvertakingPossibility"
    RESTRICTED_MANOEUVRE = "RestrictedManoeuvre"
    VEHICLE_TYPE_AT_POINT = "VehicleTypeAtPoint"
