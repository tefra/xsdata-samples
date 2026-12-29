from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StView(StrEnum):
    NONE = "none"
    PRINT = "print"
    OUTLINE = "outline"
    MASTER_PAGES = "masterPages"
    NORMAL = "normal"
    WEB = "web"
