from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class NonVehicularRoadUserTypeEnum1(StrEnum):
    CATTLE_DRIVE = "cattleDrive"
    PEDESTRIANS = "pedestrians"
    RIDDEN_OR_ACCOMPANIED_HORSES = "riddenOrAccompaniedHorses"
    CATTLE = "cattle"
    EQUESTRIAN = "equestrian"
    EXTENDED = "_extended"
