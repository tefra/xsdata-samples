from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeBuoyBaseTypeValue(StrEnum):
    BLACK_RED_FL2 = "BLACK_RED_FL2"
    GREEN = "GREEN"
    GREEN_RED_GFL = "GREEN_RED_GFL"
    Q3_VQ3 = "Q3_VQ3"
    Q6_VQ6 = "Q6_VQ6"
    Q9_VQ9 = "Q9_VQ9"
    Q_VQ = "Q_VQ"
    RED = "RED"
    RED_GREEN_RFL = "RED_GREEN_RFL"
    RED_WHITE = "RED_WHITE"
    WHITE = "WHITE"
    YELLOW = "YELLOW"
