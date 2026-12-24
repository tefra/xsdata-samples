from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class VmsTypeEnum1(StrEnum):
    COLOUR_GRAPHIC = "colourGraphic"
    ROTATING_PRISM_SIGN = "rotatingPrismSign"
    MONOCHROME_GRAPHIC = "monochromeGraphic"
    SIMPLE_MATRIX_SIGN = "simpleMatrixSign"
    FULL_MATRIX_SIGN = "fullMatrixSign"
    ROLLER_BLIND_SIGN = "rollerBlindSign"
    VIRTUAL_VMS = "virtualVms"
    OTHER = "other"
    EXTENDED = "_extended"
