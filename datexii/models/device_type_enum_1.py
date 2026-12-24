from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


class DeviceTypeEnum1(StrEnum):
    ACCESS_CONTROL = "accessControl"
    CAMERA = "camera"
    FIRE_DETECTION = "fireDetection"
    FIREFIGHTING_DEVICE = "firefightingDevice"
    ITS_STATION = "itsStation"
    LIGHTING = "lighting"
    METEOROLOGICAL = "meteorological"
    ROADSIDE_TELEPHONE = "roadsideTelephone"
    TOLLING_DEVICE = "tollingDevice"
    TRAFFIC_DETECTOR = "trafficDetector"
    VENTILATION = "ventilation"
    PARKING_GUIDANCE = "parkingGuidance"
    PARKING_MANAGEMENT = "parkingManagement"
    ROADSIDE_EQUIPMENT = "roadsideEquipment"
    TRAFFIC_SIGNAL = "trafficSignal"
    TRANSPORT_LINK = "transportLink"
    TRANSPORT_ROUTE = "transportRoute"
    TUNNEL = "tunnel"
    VEHICLE = "vehicle"
    VMS = "vms"
    OTHER = "other"
    EXTENDED = "_extended"
