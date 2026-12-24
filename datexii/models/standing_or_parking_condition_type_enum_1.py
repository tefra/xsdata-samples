from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class StandingOrParkingConditionTypeEnum1(StrEnum):
    ELECTRIC_VEHICLE_DURING_CHARGING = "electricVehicleDuringCharging"
    FOOTWAY_ALSO = "footwayAlso"
    FOOTWAY_ONLY = "footwayOnly"
    GETTING_IN_AND_OUT_OF_AVEHICLE = "gettingInAndOutOfAVehicle"
    KERBSIDE_ALSO = "kerbsideAlso"
    KERBSIDE_ONLY = "kerbsideOnly"
    LOADING_AND_UNLOADING = "loadingAndUnloading"
    VERGE_ALSO = "vergeAlso"
    VERGE_ONLY = "vergeOnly"
    EXTENDED = "_extended"
