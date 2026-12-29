from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StPictureFormat(StrEnum):
    STRETCH = "stretch"
    STACK = "stack"
    STACK_SCALE = "stackScale"
