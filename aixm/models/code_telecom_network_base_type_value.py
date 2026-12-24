from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeTelecomNetworkBaseTypeValue(StrEnum):
    AFTN = "AFTN"
    AMHS = "AMHS"
    INTERNET = "INTERNET"
    SITA = "SITA"
    ACARS = "ACARS"
    ADNS = "ADNS"
