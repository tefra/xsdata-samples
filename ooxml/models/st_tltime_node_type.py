from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTltimeNodeType(StrEnum):
    CLICK_EFFECT = "clickEffect"
    WITH_EFFECT = "withEffect"
    AFTER_EFFECT = "afterEffect"
    MAIN_SEQ = "mainSeq"
    INTERACTIVE_SEQ = "interactiveSeq"
    CLICK_PAR = "clickPar"
    WITH_GROUP = "withGroup"
    AFTER_GROUP = "afterGroup"
    TM_ROOT = "tmRoot"
