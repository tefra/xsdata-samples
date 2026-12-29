from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StConnectType(StrEnum):
    NONE = "none"
    RECT = "rect"
    SEGMENTS = "segments"
    CUSTOM = "custom"
