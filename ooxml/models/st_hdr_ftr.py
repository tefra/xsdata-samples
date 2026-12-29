from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StHdrFtr(StrEnum):
    EVEN = "even"
    DEFAULT = "default"
    FIRST = "first"
