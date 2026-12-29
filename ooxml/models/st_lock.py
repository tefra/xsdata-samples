from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StLock(StrEnum):
    SDT_LOCKED = "sdtLocked"
    CONTENT_LOCKED = "contentLocked"
    UNLOCKED = "unlocked"
    SDT_CONTENT_LOCKED = "sdtContentLocked"
