from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAtcreportingBaseTypeValue(StrEnum):
    COMPULSORY = "COMPULSORY"
    ON_REQUEST = "ON_REQUEST"
    NO_REPORT = "NO_REPORT"
