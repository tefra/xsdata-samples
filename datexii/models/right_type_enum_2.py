from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class RightTypeEnum2(StrEnum):
    ONE_TIME_USE_PARKING = "oneTimeUseParking"
    PERMIT_PARKING = "permitParking"
    LOADING_UNLOADING = "loadingUnloading"
    SETDOWN_PICKUP = "setdownPickup"
    WAITING = "waiting"
    ACCESS_PERMISSION = "accessPermission"
    DOING_RESERVATION = "doingReservation"
    ELECTRIC_CHARGING = "electricCharging"
    EXTENDED = "_extended"
