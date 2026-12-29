from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StRestartNumber(StrEnum):
    CONTINUOUS = "continuous"
    EACH_SECT = "eachSect"
    EACH_PAGE = "eachPage"
