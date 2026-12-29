from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StShape(StrEnum):
    CONE = "cone"
    CONE_TO_MAX = "coneToMax"
    BOX = "box"
    CYLINDER = "cylinder"
    PYRAMID = "pyramid"
    PYRAMID_TO_MAX = "pyramidToMax"
