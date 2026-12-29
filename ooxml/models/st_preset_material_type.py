from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StPresetMaterialType(StrEnum):
    LEGACY_MATTE = "legacyMatte"
    LEGACY_PLASTIC = "legacyPlastic"
    LEGACY_METAL = "legacyMetal"
    LEGACY_WIREFRAME = "legacyWireframe"
    MATTE = "matte"
    PLASTIC = "plastic"
    METAL = "metal"
    WARM_MATTE = "warmMatte"
    TRANSLUCENT_POWDER = "translucentPowder"
    POWDER = "powder"
    DK_EDGE = "dkEdge"
    SOFT_EDGE = "softEdge"
    CLEAR = "clear"
    FLAT = "flat"
    SOFTMETAL = "softmetal"
