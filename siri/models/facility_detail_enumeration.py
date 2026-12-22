from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class FacilityDetailEnumeration(StrEnum):
    """
    Detail Levels for Facility Points Request. (since SIRI 2.0).

    :cvar MINIMUM: Return only the name and identifier of the Facility.
    :cvar NORMAL: Return name, identifier and coordinates of the
        Facility.
    :cvar FULL: Return all available data for each Facility.
    """

    MINIMUM = "minimum"
    NORMAL = "normal"
    FULL = "full"
