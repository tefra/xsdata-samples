from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StPatternType(StrEnum):
    NONE = "none"
    SOLID = "solid"
    MEDIUM_GRAY = "mediumGray"
    DARK_GRAY = "darkGray"
    LIGHT_GRAY = "lightGray"
    DARK_HORIZONTAL = "darkHorizontal"
    DARK_VERTICAL = "darkVertical"
    DARK_DOWN = "darkDown"
    DARK_UP = "darkUp"
    DARK_GRID = "darkGrid"
    DARK_TRELLIS = "darkTrellis"
    LIGHT_HORIZONTAL = "lightHorizontal"
    LIGHT_VERTICAL = "lightVertical"
    LIGHT_DOWN = "lightDown"
    LIGHT_UP = "lightUp"
    LIGHT_GRID = "lightGrid"
    LIGHT_TRELLIS = "lightTrellis"
    GRAY125 = "gray125"
    GRAY0625 = "gray0625"
