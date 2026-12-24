from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class VehicleDriverNotificationEnumSimple(StrEnum):
    """
    :cvar ACTIVATE: Software package shall be activated.
    :cvar CANCEL: Cancellation of the campaign.
    :cvar FINISH: Finish notification
    :cvar PROCESS: Processing of software package shall be executed
    :cvar ROLL_BACK: Software package shall be rolled back.
    :cvar TRANSFER: Software shall be transferred to the vehicle.
    """

    ACTIVATE = "ACTIVATE"
    CANCEL = "CANCEL"
    FINISH = "FINISH"
    PROCESS = "PROCESS"
    ROLL_BACK = "ROLL-BACK"
    TRANSFER = "TRANSFER"
