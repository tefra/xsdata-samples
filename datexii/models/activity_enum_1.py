from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ActivityEnum1(StrEnum):
    OPEN_FIRE = "openFire"
    OVERNIGHT_PARKING = "overnightParking"
    PICNIC = "picnic"
    SMOKING = "smoking"
    CAMPING = "camping"
    HANDLING_HAZARDOUS_MATERIAL = "handlingHazardousMaterial"
    BARBECUE = "barbecue"
    OTHER = "other"
    EXTENDED = "_extended"
