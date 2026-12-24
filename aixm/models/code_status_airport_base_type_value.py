from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeStatusAirportBaseTypeValue(StrEnum):
    NORMAL = "NORMAL"
    LIMITED = "LIMITED"
    CLOSED = "CLOSED"
