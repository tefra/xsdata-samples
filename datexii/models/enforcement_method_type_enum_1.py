from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


class EnforcementMethodTypeEnum1(StrEnum):
    CAMERA = "camera"
    MANUAL_STICKER_INSPECTION = "manualStickerInspection"
    CHECKING_VEHICLE_PAPERS = "checkingVehiclePapers"
    MOBILE_LICENSE_PLATE_CONTROLS = "mobileLicensePlateControls"
    OTHER = "other"
    EXTENDED = "_extended"
