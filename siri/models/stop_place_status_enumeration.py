from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class StopPlaceStatusEnumeration(StrEnum):
    LIMITED_ACCESS = "limitedAccess"
    CLOSED = "closed"
    ATTENTION = "attention"
