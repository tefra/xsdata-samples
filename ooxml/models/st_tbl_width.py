from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StTblWidth(StrEnum):
    NIL = "nil"
    PCT = "pct"
    DXA = "dxa"
    AUTO = "auto"
