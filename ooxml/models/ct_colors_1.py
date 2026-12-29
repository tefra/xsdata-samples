from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_hsl_color import CtHslColor
from ooxml.models.ct_preset_color import CtPresetColor
from ooxml.models.ct_sc_rgb_color import CtScRgbColor
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_system_color import CtSystemColor
from ooxml.models.st_clr_app_method import StClrAppMethod
from ooxml.models.st_hue_dir import StHueDir

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtColors1:
    class Meta:
        name = "CT_Colors"

    choice: list[
        CtScRgbColor
        | CtSrgbColor
        | CtHslColor
        | CtSystemColor
        | CtSchemeColor
        | CtPresetColor
    ] = field(
        default_factory=list,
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
        },
    )
    meth: StClrAppMethod = field(
        default=StClrAppMethod.SPAN,
        metadata={
            "type": "Attribute",
        },
    )
    hue_dir: StHueDir = field(
        default=StHueDir.CW,
        metadata={
            "name": "hueDir",
            "type": "Attribute",
        },
    )
