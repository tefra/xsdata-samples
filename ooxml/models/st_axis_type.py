from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StAxisType(StrEnum):
    SELF = "self"
    CH = "ch"
    DES = "des"
    DES_OR_SELF = "desOrSelf"
    PAR = "par"
    ANCST = "ancst"
    ANCST_OR_SELF = "ancstOrSelf"
    FOLLOW_SIB = "followSib"
    PRECED_SIB = "precedSib"
    FOLLOW = "follow"
    PRECED = "preced"
    ROOT = "root"
    NONE = "none"
