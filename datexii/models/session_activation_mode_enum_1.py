from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class SessionActivationModeEnum1(StrEnum):
    PAY_BY_PLATE = "payByPlate"
    PAY_BY_SPACE = "payBySpace"
    PAY_AND_DISPLAY = "payAndDisplay"
    TICKET = "ticket"
    PERMIT = "permit"
    APP = "app"
    EXTENDED = "_extended"
