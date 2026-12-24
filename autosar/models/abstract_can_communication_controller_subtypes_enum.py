from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class AbstractCanCommunicationControllerSubtypesEnum(StrEnum):
    ABSTRACT_CAN_COMMUNICATION_CONTROLLER = (
        "ABSTRACT-CAN-COMMUNICATION-CONTROLLER"
    )
    CAN_COMMUNICATION_CONTROLLER = "CAN-COMMUNICATION-CONTROLLER"
    TTCAN_COMMUNICATION_CONTROLLER = "TTCAN-COMMUNICATION-CONTROLLER"
