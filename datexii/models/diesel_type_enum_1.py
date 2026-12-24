from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class DieselTypeEnum1(StrEnum):
    CAR_DIESEL = "carDiesel"
    TRUCK_DIESEL = "truckDiesel"
    BIO_DIESEL = "bioDiesel"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
