from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTltimeNodeMasterRelation(StrEnum):
    SAME_CLICK = "sameClick"
    LAST_CLICK = "lastClick"
    NEXT_CLICK = "nextClick"
