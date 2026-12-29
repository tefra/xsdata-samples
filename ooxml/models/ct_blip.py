from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_alpha_bi_level_effect import CtAlphaBiLevelEffect
from ooxml.models.ct_alpha_ceiling_effect import CtAlphaCeilingEffect
from ooxml.models.ct_alpha_floor_effect import CtAlphaFloorEffect
from ooxml.models.ct_alpha_inverse_effect import CtAlphaInverseEffect
from ooxml.models.ct_alpha_modulate_fixed_effect import (
    CtAlphaModulateFixedEffect,
)
from ooxml.models.ct_alpha_outset_effect import CtAlphaOutsetEffect
from ooxml.models.ct_alpha_replace_effect import CtAlphaReplaceEffect
from ooxml.models.ct_bi_level_effect import CtBiLevelEffect
from ooxml.models.ct_blur_effect import CtBlurEffect
from ooxml.models.ct_color_change_effect import CtColorChangeEffect
from ooxml.models.ct_color_replace_effect import CtColorReplaceEffect
from ooxml.models.ct_duotone_effect import CtDuotoneEffect
from ooxml.models.ct_effect_reference import CtEffectReference
from ooxml.models.ct_glow_effect import CtGlowEffect
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_grayscale_effect import CtGrayscaleEffect
from ooxml.models.ct_group_fill_properties import CtGroupFillProperties
from ooxml.models.ct_hsleffect import CtHsleffect
from ooxml.models.ct_inner_shadow_effect import CtInnerShadowEffect
from ooxml.models.ct_luminance_effect import CtLuminanceEffect
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_outer_shadow_effect import CtOuterShadowEffect
from ooxml.models.ct_pattern_fill_properties import CtPatternFillProperties
from ooxml.models.ct_preset_shadow_effect import CtPresetShadowEffect
from ooxml.models.ct_reflection_effect import CtReflectionEffect
from ooxml.models.ct_relative_offset_effect import CtRelativeOffsetEffect
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_soft_edges_effect import CtSoftEdgesEffect
from ooxml.models.ct_solid_color_fill_properties import (
    CtSolidColorFillProperties,
)
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_tile_info_properties import CtTileInfoProperties
from ooxml.models.ct_tint_effect import CtTintEffect
from ooxml.models.ct_transform_effect import CtTransformEffect
from ooxml.models.st_blend_mode import StBlendMode
from ooxml.models.st_blip_compression import StBlipCompression
from ooxml.models.st_effect_container_type import StEffectContainerType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtBlip:
    class Meta:
        name = "CT_Blip"

    choice: list[
        CtAlphaBiLevelEffect
        | CtAlphaCeilingEffect
        | CtAlphaFloorEffect
        | CtAlphaInverseEffect
        | CtAlphaModulateEffect
        | CtAlphaModulateFixedEffect
        | CtAlphaReplaceEffect
        | CtBiLevelEffect
        | CtBlurEffect
        | CtColorChangeEffect
        | CtColorReplaceEffect
        | CtDuotoneEffect
        | CtFillOverlayEffect
        | CtGrayscaleEffect
        | CtHsleffect
        | CtLuminanceEffect
        | CtTintEffect
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "alphaBiLevel",
                    "type": CtAlphaBiLevelEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaCeiling",
                    "type": CtAlphaCeilingEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaFloor",
                    "type": CtAlphaFloorEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaInv",
                    "type": CtAlphaInverseEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaMod",
                    "type": ForwardRef("CtAlphaModulateEffect"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaModFix",
                    "type": CtAlphaModulateFixedEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaRepl",
                    "type": CtAlphaReplaceEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "biLevel",
                    "type": CtBiLevelEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blur",
                    "type": CtBlurEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "clrChange",
                    "type": CtColorChangeEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "clrRepl",
                    "type": CtColorReplaceEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "duotone",
                    "type": CtDuotoneEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "fillOverlay",
                    "type": ForwardRef("CtFillOverlayEffect"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grayscl",
                    "type": CtGrayscaleEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "hsl",
                    "type": CtHsleffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lum",
                    "type": CtLuminanceEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "tint",
                    "type": CtTintEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    embed: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    link: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    cstate: StBlipCompression = field(
        default=StBlipCompression.NONE,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtBlipFillProperties:
    class Meta:
        name = "CT_BlipFillProperties"

    blip: CtBlip | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    src_rect: CtRelativeRect | None = field(
        default=None,
        metadata={
            "name": "srcRect",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    tile_or_stretch: CtTileInfoProperties | CtStretchInfoProperties | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "tile",
                        "type": CtTileInfoProperties,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                    {
                        "name": "stretch",
                        "type": CtStretchInfoProperties,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                ),
            },
        )
    )
    dpi: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rot_with_shape: bool | None = field(
        default=None,
        metadata={
            "name": "rotWithShape",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtFillEffect:
    class Meta:
        name = "CT_FillEffect"

    choice: (
        CtNoFillProperties
        | CtSolidColorFillProperties
        | CtGradientFillProperties
        | CtBlipFillProperties
        | CtPatternFillProperties
        | CtGroupFillProperties
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "noFill",
                    "type": CtNoFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "solidFill",
                    "type": CtSolidColorFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "gradFill",
                    "type": CtGradientFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blipFill",
                    "type": CtBlipFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "pattFill",
                    "type": CtPatternFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grpFill",
                    "type": CtGroupFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )


@dataclass(kw_only=True)
class CtFillOverlayEffect:
    class Meta:
        name = "CT_FillOverlayEffect"

    choice: (
        CtNoFillProperties
        | CtSolidColorFillProperties
        | CtGradientFillProperties
        | CtBlipFillProperties
        | CtPatternFillProperties
        | CtGroupFillProperties
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "noFill",
                    "type": CtNoFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "solidFill",
                    "type": CtSolidColorFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "gradFill",
                    "type": CtGradientFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blipFill",
                    "type": CtBlipFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "pattFill",
                    "type": CtPatternFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grpFill",
                    "type": CtGroupFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
    blend: StBlendMode = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class CtEffectContainer:
    class Meta:
        name = "CT_EffectContainer"

    choice: list[
        CtEffectContainer
        | CtEffectReference
        | CtAlphaBiLevelEffect
        | CtAlphaCeilingEffect
        | CtAlphaFloorEffect
        | CtAlphaInverseEffect
        | CtAlphaModulateEffect
        | CtAlphaModulateFixedEffect
        | CtAlphaOutsetEffect
        | CtAlphaReplaceEffect
        | CtBiLevelEffect
        | CtBlendEffect
        | CtBlurEffect
        | CtColorChangeEffect
        | CtColorReplaceEffect
        | CtDuotoneEffect
        | CtFillEffect
        | CtFillOverlayEffect
        | CtGlowEffect
        | CtGrayscaleEffect
        | CtHsleffect
        | CtInnerShadowEffect
        | CtLuminanceEffect
        | CtOuterShadowEffect
        | CtPresetShadowEffect
        | CtReflectionEffect
        | CtRelativeOffsetEffect
        | CtSoftEdgesEffect
        | CtTintEffect
        | CtTransformEffect
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "cont",
                    "type": ForwardRef("CtEffectContainer"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "effect",
                    "type": CtEffectReference,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaBiLevel",
                    "type": CtAlphaBiLevelEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaCeiling",
                    "type": CtAlphaCeilingEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaFloor",
                    "type": CtAlphaFloorEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaInv",
                    "type": CtAlphaInverseEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaMod",
                    "type": ForwardRef("CtAlphaModulateEffect"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaModFix",
                    "type": CtAlphaModulateFixedEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaOutset",
                    "type": CtAlphaOutsetEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaRepl",
                    "type": CtAlphaReplaceEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "biLevel",
                    "type": CtBiLevelEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blend",
                    "type": ForwardRef("CtBlendEffect"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blur",
                    "type": CtBlurEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "clrChange",
                    "type": CtColorChangeEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "clrRepl",
                    "type": CtColorReplaceEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "duotone",
                    "type": CtDuotoneEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "fill",
                    "type": CtFillEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "fillOverlay",
                    "type": CtFillOverlayEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "glow",
                    "type": CtGlowEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grayscl",
                    "type": CtGrayscaleEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "hsl",
                    "type": CtHsleffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "innerShdw",
                    "type": CtInnerShadowEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lum",
                    "type": CtLuminanceEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "outerShdw",
                    "type": CtOuterShadowEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "prstShdw",
                    "type": CtPresetShadowEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "reflection",
                    "type": CtReflectionEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "relOff",
                    "type": CtRelativeOffsetEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "softEdge",
                    "type": CtSoftEdgesEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "tint",
                    "type": CtTintEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "xfrm",
                    "type": CtTransformEffect,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    type_value: StEffectContainerType = field(
        default=StEffectContainerType.SIB,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtAlphaModulateEffect:
    class Meta:
        name = "CT_AlphaModulateEffect"

    cont: CtEffectContainer = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )


@dataclass(kw_only=True)
class CtBlendEffect:
    class Meta:
        name = "CT_BlendEffect"

    cont: CtEffectContainer = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    blend: StBlendMode = field(
        metadata={
            "type": "Attribute",
        }
    )
