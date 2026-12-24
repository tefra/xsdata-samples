from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodePassengerServiceBaseTypeValue(StrEnum):
    CUST = "CUST"
    SAN = "SAN"
    SECUR = "SECUR"
    VET = "VET"
    HOTEL = "HOTEL"
    TRANSPORT = "TRANSPORT"
    REST = "REST"
    INFO = "INFO"
    BANK = "BANK"
    POST = "POST"
    MEDIC = "MEDIC"
