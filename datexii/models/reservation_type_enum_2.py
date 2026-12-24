from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class ReservationTypeEnum2(StrEnum):
    OPTIONAL = "optional"
    MANDATORY = "mandatory"
    NOT_AVAILABLE = "notAvailable"
    PARTLY = "partly"
    UNKNOWN = "unknown"
    UNSPECIFIED = "unspecified"
    EXTENDED = "_extended"
