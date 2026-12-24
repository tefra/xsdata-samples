from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class TruckParkingDynamicManagementEnum1(StrEnum):
    COMPACT_PARKING = "compactParking"
    QUEUE_PARKING = "queueParking"
    NO_DYNAMIC_PARKING_MANAGEMENT = "noDynamicParkingManagement"
    OTHER = "other"
    EXTENDED = "_extended"
