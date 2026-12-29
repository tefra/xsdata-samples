from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StWrap(StrEnum):
    AUTO = "auto"
    NOT_BESIDE = "notBeside"
    AROUND = "around"
    TIGHT = "tight"
    THROUGH = "through"
    NONE = "none"
