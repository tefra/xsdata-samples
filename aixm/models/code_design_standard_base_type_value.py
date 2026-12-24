from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeDesignStandardBaseTypeValue(StrEnum):
    PANS_OPS = "PANS_OPS"
    TERPS = "TERPS"
    CANADA_TERPS = "CANADA_TERPS"
    NATO = "NATO"
