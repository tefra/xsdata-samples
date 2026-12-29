from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StBlipCompression(StrEnum):
    EMAIL = "email"
    SCREEN = "screen"
    PRINT = "print"
    HQPRINT = "hqprint"
    NONE = "none"
