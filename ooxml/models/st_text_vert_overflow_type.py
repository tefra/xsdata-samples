from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTextVertOverflowType(StrEnum):
    OVERFLOW = "overflow"
    ELLIPSIS = "ellipsis"
    CLIP = "clip"
