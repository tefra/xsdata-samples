from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTltimeNodeFillType(StrEnum):
    REMOVE = "remove"
    FREEZE = "freeze"
    HOLD = "hold"
    TRANSITION = "transition"
