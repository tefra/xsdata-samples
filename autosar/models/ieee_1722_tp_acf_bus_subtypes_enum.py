from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpAcfBusSubtypesEnum(StrEnum):
    IEEE_1722_TP_ACF_BUS = "IEEE-1722-TP-ACF-BUS"
    IEEE_1722_TP_ACF_CAN = "IEEE-1722-TP-ACF-CAN"
    IEEE_1722_TP_ACF_LIN = "IEEE-1722-TP-ACF-LIN"
