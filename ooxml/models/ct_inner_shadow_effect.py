from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_hsl_color import CtHslColor
from ooxml.models.ct_preset_color import CtPresetColor
from ooxml.models.ct_sc_rgb_color import CtScRgbColor
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_system_color import CtSystemColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtInnerShadowEffect:
    class Meta:
        name = "CT_InnerShadowEffect"

    choice: (
        CtScRgbColor
        | CtSrgbColor
        | CtHslColor
        | CtSystemColor
        | CtSchemeColor
        | CtPresetColor
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "scrgbClr",
                    "type": CtScRgbColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "srgbClr",
                    "type": CtSrgbColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "hslClr",
                    "type": CtHslColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "sysClr",
                    "type": CtSystemColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "schemeClr",
                    "type": CtSchemeColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "prstClr",
                    "type": CtPresetColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
    blur_rad: int = field(
        default=0,
        metadata={
            "name": "blurRad",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    dist: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    dir: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        },
    )
