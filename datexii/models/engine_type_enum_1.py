from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


class EngineTypeEnum1(StrEnum):
    ELECTRIC_MOTOR = "electricMotor"
    HYBRID = "hybrid"
    INTERNAL_COMBUSTION_ENGINE = "internalCombustionEngine"
    OTHER = "other"
    EXTENDED = "_extended"
