from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StLevelSuffix(StrEnum):
    TAB = "tab"
    SPACE = "space"
    NOTHING = "nothing"
