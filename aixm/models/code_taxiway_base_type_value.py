from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeTaxiwayBaseTypeValue(StrEnum):
    AIR = "AIR"
    GND = "GND"
    EXIT = "EXIT"
    FASTEXIT = "FASTEXIT"
    STUB = "STUB"
    TURN_AROUND = "TURN_AROUND"
    PARALLEL = "PARALLEL"
    BYPASS = "BYPASS"
