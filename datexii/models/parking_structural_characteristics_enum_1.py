from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingStructuralCharacteristicsEnum1(StrEnum):
    DRIVE_THROUGH = "driveThrough"
    OPEN_AIR = "openAir"
    EVEN_SURFACE = "evenSurface"
    KERBSIDE = "kerbside"
    SOFT_SHOULDER = "softShoulder"
    EXTENDED = "_extended"
