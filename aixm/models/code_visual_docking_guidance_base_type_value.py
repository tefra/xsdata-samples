from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeVisualDockingGuidanceBaseTypeValue(StrEnum):
    AGNIS = "AGNIS"
    PAPA = "PAPA"
    SAFE_GATE = "SAFE_GATE"
    SAFE_DOC = "SAFE_DOC"
    APIS = "APIS"
    A_VDGS = "A_VDGS"
    AGNIS_STOP = "AGNIS_STOP"
    AGNIS_PAPA = "AGNIS_PAPA"
