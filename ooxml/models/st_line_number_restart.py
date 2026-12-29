from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StLineNumberRestart(StrEnum):
    NEW_PAGE = "newPage"
    NEW_SECTION = "newSection"
    CONTINUOUS = "continuous"
