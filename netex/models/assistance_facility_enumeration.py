from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AssistanceFacilityEnumeration(StrEnum):
    """
    Allowed values for Assistance Facility.
    """

    PERSONAL_ASSISTANCE = "personalAssistance"
    BOARDING_ASSISTANCE = "boardingAssistance"
    WHEELCHAIR_ASSISTANCE = "wheelchairAssistance"
    UNACCOMPANIED_MINOR_ASSISTANCE = "unaccompaniedMinorAssistance"
    WHEELCHAIR_USE = "wheelchairUse"
    CONDUCTOR = "conductor"
    INFORMATION = "information"
    OTHER = "other"
    NONE = "none"
    ANY = "any"
