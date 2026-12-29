from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StFileType(StrEnum):
    MAC = "mac"
    WIN = "win"
    DOS = "dos"
    LIN = "lin"
    OTHER = "other"
