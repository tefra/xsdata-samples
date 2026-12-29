from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StTextEffect(StrEnum):
    BLINK_BACKGROUND = "blinkBackground"
    LIGHTS = "lights"
    ANTS_BLACK = "antsBlack"
    ANTS_RED = "antsRed"
    SHIMMER = "shimmer"
    SPARKLE = "sparkle"
    NONE = "none"
