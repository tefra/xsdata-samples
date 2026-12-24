from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class AccessEquipmentEnum1(StrEnum):
    BARRIER = "barrier"
    TRAFFIC_SIGNAL = "trafficSignal"
    TICKET_BUTTON_MACHINE = "ticketButtonMachine"
    TICKET_CARD_MACHINE = "ticketCardMachine"
    PAY_AND_EXIT_MACHINE = "payAndExitMachine"
    STAIRCASE = "staircase"
    ELEVATOR = "elevator"
    OTHER = "other"
    EXTENDED = "_extended"
