from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class EmergencyServiceEnumeration(StrEnum):
    """
    Allowed values for Emergency Service Facility.
    """

    POLICE = "police"
    FIRE = "fire"
    FIRST_AID = "firstAid"
    SOS_POINT = "sosPoint"
    OTHER = "other"
