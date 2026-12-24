from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class TrafficRegulationOrderStatusEnum1(StrEnum):
    MADE_AND_IMPLEMENTED = "madeAndImplemented"
    MADE_AND_PARTIALLY_IMPLEMENTED = "madeAndPartiallyImplemented"
    MADE_BUT_NOT_IMPLEMENTED = "madeButNotImplemented"
    PARTIALLY_WITHDRAWN = "partiallyWithdrawn"
    PLANNED = "planned"
    WITHDRAWN = "withdrawn"
    EXTENDED = "_extended"
