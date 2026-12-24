from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class ChargingModeEnum2(StrEnum):
    MODE1_AC1P = "mode1AC1p"
    MODE1_AC3P = "mode1AC3p"
    MODE2_AC1P = "mode2AC1p"
    MODE2_AC3P = "mode2AC3p"
    MODE3_AC3P = "mode3AC3p"
    MODE4_DC = "mode4DC"
    LEGACY_INDUCTIVE = "legacyInductive"
    CCS = "ccs"
    OTHER = "other"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
