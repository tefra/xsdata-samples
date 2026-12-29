from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StElementType(StrEnum):
    ALL = "all"
    DOC = "doc"
    NODE = "node"
    NORM = "norm"
    NON_NORM = "nonNorm"
    ASST = "asst"
    NON_ASST = "nonAsst"
    PAR_TRANS = "parTrans"
    PRES = "pres"
    SIB_TRANS = "sibTrans"
