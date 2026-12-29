from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StDocPartType(StrEnum):
    NONE = "none"
    NORMAL = "normal"
    AUTO_EXP = "autoExp"
    TOOLBAR = "toolbar"
    SPELLER = "speller"
    FORM_FLD = "formFld"
    BB_PLC_HDR = "bbPlcHdr"
