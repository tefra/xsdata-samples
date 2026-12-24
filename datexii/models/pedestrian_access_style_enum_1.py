from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class PedestrianAccessStyleEnum1(StrEnum):
    CARGO_SHIPPING_DOOR = "cargoShippingDoor"
    DOOR = "door"
    DOOR_WITH_ACCESS_CREDENTIAL = "doorWithAccessCredential"
    DOOR_WITH_SECURITY_REVIEW = "doorWithSecurityReview"
    EMERGENCY_EXIT_DOOR = "emergencyExitDoor"
    EXTENDED = "_extended"
