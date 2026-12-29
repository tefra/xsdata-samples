from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTextHorzOverflowType(StrEnum):
    OVERFLOW = "overflow"
    CLIP = "clip"
