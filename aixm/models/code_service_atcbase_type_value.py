from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeServiceAtcbaseTypeValue(StrEnum):
    ACS = "ACS"
    UAC = "UAC"
    OACS = "OACS"
    APP = "APP"
    TWR = "TWR"
    ADVS = "ADVS"
    EFAS = "EFAS"
    CTAF = "CTAF"
