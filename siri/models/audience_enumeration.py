from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class AudienceEnumeration(StrEnum):
    """
    Values for Audience.
    """

    PUBLIC = "public"
    EMERGENCY_SERVICES = "emergencyServices"
    STAFF = "staff"
    STATION_STAFF = "stationStaff"
    MANAGEMENT = "management"
    AUTHORITIES = "authorities"
    INFO_SERVICES = "infoServices"
    TRANSPORT_OPERATORS = "transportOperators"
