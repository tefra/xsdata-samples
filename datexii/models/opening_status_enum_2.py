from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class OpeningStatusEnum2(StrEnum):
    OPEN = "open"
    OPEN_WITH_SERVICE_LIMITATION = "openWithServiceLimitation"
    CLOSED = "closed"
    CLOSED_ON_HOLIDAY = "closedOnHoliday"
    CLOSED_ON_MAINTENANCE = "closedOnMaintenance"
    TEMPORARILY_CLOSED = "temporarilyClosed"
    STATUS_UNKNOWN = "statusUnknown"
    OTHER = "other"
    EXTENDED = "_extended"
