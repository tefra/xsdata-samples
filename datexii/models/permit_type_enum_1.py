from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class PermitTypeEnum1(StrEnum):
    ELECTRONIC = "electronic"
    OTHER = "other"
    PAPER = "paper"
    STICKER = "sticker"
    EXTENDED = "_extended"
