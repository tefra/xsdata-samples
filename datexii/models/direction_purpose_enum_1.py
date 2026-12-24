from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class DirectionPurposeEnum1(StrEnum):
    INBOUND = "inbound"
    OUTBOUND = "outbound"
    EXTENDED = "_extended"
