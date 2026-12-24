from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


class DeviceComponentEnum1(StrEnum):
    AMBIENT_LIGHT_MONITOR = "ambientLightMonitor"
    CABINET = "cabinet"
    COMMUNICATIONS_EQUIPMENT = "communicationsEquipment"
    CONTROLLER = "controller"
    DISPLAY = "display"
    FAN = "fan"
    GENERAL_PURPOSE_IO_PORT = "generalPurposeIoPort"
    HEATER = "heater"
    POWER_SUPPLY = "powerSupply"
    PROCESSOR = "processor"
    SENSOR = "sensor"
    OTHER = "other"
    EXTENDED = "_extended"
