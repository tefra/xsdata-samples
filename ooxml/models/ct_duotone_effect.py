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
class CtDuotoneEffect:
    class Meta:
        name = "CT_DuotoneEffect"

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
                    "max_occurs": 2,
                },
                {
                    "name": "srgbClr",
                    "type": CtSrgbColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    "max_occurs": 2,
                },
                {
                    "name": "hslClr",
                    "type": CtHslColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    "max_occurs": 2,
                },
                {
                    "name": "sysClr",
                    "type": CtSystemColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    "max_occurs": 2,
                },
                {
                    "name": "schemeClr",
                    "type": CtSchemeColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    "max_occurs": 2,
                },
                {
                    "name": "prstClr",
                    "type": CtPresetColor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    "max_occurs": 2,
                },
            ),
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )
