from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StExtrusionPlane(StrEnum):
    XY = "XY"
    ZX = "ZX"
    YZ = "YZ"
