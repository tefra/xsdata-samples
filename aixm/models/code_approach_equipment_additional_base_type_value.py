from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeApproachEquipmentAdditionalBaseTypeValue(StrEnum):
    ADF = "ADF"
    DME = "DME"
    RADAR = "RADAR"
    RADARDME = "RADARDME"
    VORLOC = "VORLOC"
    DUALVORDME = "DUALVORDME"
    DUALADF = "DUALADF"
    ADFMA = "ADFMA"
    SPECIAL = "SPECIAL"
    DUALVHF = "DUALVHF"
    GPSRNP3 = "GPSRNP3"
    ADFILS = "ADFILS"
    DUALADF_DME = "DUALADF_DME"
    RADAR_RNAV = "RADAR_RNAV"
