from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpAcfCanMessageTypeEnumSimple(StrEnum):
    """
    :cvar CAN: Defines the ACF CAN stream to use the ACF_CAN message
        type.
    :cvar CAN_BRIEF: Defines the ACF CAN stream to use the ACF_CAN_BRIEF
        message type.
    """

    CAN = "CAN"
    CAN_BRIEF = "CAN-BRIEF"
