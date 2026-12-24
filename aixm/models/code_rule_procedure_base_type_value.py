from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeRuleProcedureBaseTypeValue(StrEnum):
    RULE = "RULE"
    LAW = "LAW"
    PROCEDURE = "PROCEDURE"
    PRACTICE = "PRACTICE"
    ICAO_DIFF = "ICAO_DIFF"
