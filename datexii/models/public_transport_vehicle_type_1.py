from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


class PublicTransportVehicleType1(StrEnum):
    BUS = "bus"
    COACH = "coach"
    MINI_BUS = "miniBus"
    SUBWAY = "subway"
    TAXI = "taxi"
    TRAIN = "train"
    TRAM = "tram"
    EXTENDED = "_extended"
