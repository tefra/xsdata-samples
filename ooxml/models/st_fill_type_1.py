from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StFillType1(StrEnum):
    GRADIENT_CENTER = "gradientCenter"
    SOLID = "solid"
    PATTERN = "pattern"
    TILE = "tile"
    FRAME = "frame"
    GRADIENT_UNSCALED = "gradientUnscaled"
    GRADIENT_RADIAL = "gradientRadial"
    GRADIENT = "gradient"
    BACKGROUND = "background"
