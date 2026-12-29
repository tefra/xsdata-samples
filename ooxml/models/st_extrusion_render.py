from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StExtrusionRender(StrEnum):
    SOLID = "solid"
    WIRE_FRAME = "wireFrame"
    BOUNDING_CUBE = "boundingCube"
