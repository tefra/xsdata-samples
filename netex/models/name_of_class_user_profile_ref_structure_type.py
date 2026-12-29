from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassUserProfileRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    UserProfile.
    """

    COMPANION_PROFILE = "CompanionProfile"
    USER_PROFILE = "UserProfile"
    VEHICLE_POOLER_PROFILE = "VehiclePoolerProfile"
