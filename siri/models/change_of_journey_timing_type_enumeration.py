from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ChangeOfJourneyTimingTypeEnumeration(StrEnum):
    RESPACING = "respacing"
    RESORPTION = "resorption"
    DEPARTURE_LAG = "departureLag"
    INTERCHANGE_SECURING = "interchangeSecuring"
    TRAFIC = "trafic"
    OTHER = "other"
