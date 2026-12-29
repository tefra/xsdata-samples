from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StPtType(StrEnum):
    NODE = "node"
    ASST = "asst"
    DOC = "doc"
    PRES = "pres"
    PAR_TRANS = "parTrans"
    SIB_TRANS = "sibTrans"
