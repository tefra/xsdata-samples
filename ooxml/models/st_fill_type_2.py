from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


class StFillType2(StrEnum):
    SOLID = "solid"
    GRADIENT = "gradient"
    GRADIENT_RADIAL = "gradientRadial"
    TILE = "tile"
    PATTERN = "pattern"
    FRAME = "frame"
