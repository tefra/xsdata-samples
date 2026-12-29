from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtFillOverlayEffect
from ooxml.models.ct_blur_effect import CtBlurEffect
from ooxml.models.ct_glow_effect import CtGlowEffect
from ooxml.models.ct_inner_shadow_effect import CtInnerShadowEffect
from ooxml.models.ct_outer_shadow_effect import CtOuterShadowEffect
from ooxml.models.ct_preset_shadow_effect import CtPresetShadowEffect
from ooxml.models.ct_reflection_effect import CtReflectionEffect
from ooxml.models.ct_soft_edges_effect import CtSoftEdgesEffect

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtEffectList:
    class Meta:
        name = "CT_EffectList"

    blur: CtBlurEffect | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    fill_overlay: CtFillOverlayEffect | None = field(
        default=None,
        metadata={
            "name": "fillOverlay",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    glow: CtGlowEffect | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    inner_shdw: CtInnerShadowEffect | None = field(
        default=None,
        metadata={
            "name": "innerShdw",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    outer_shdw: CtOuterShadowEffect | None = field(
        default=None,
        metadata={
            "name": "outerShdw",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    prst_shdw: CtPresetShadowEffect | None = field(
        default=None,
        metadata={
            "name": "prstShdw",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    reflection: CtReflectionEffect | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    soft_edge: CtSoftEdgesEffect | None = field(
        default=None,
        metadata={
            "name": "softEdge",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
