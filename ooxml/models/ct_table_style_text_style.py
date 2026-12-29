from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_font_collection import CtFontCollection
from ooxml.models.ct_font_reference import CtFontReference
from ooxml.models.ct_hsl_color import CtHslColor
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_preset_color import CtPresetColor
from ooxml.models.ct_sc_rgb_color import CtScRgbColor
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_system_color import CtSystemColor
from ooxml.models.st_on_off_style_type import StOnOffStyleType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableStyleTextStyle:
    class Meta:
        name = "CT_TableStyleTextStyle"

    font_or_font_ref: CtFontCollection | CtFontReference | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "font",
                    "type": CtFontCollection,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "fontRef",
                    "type": CtFontReference,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    choice: (
        CtScRgbColor
        | CtSrgbColor
        | CtHslColor
        | CtSystemColor
        | CtSchemeColor
        | CtPresetColor
        | None
    ) = field(
        default=None,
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
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    b: StOnOffStyleType = field(
        default=StOnOffStyleType.DEF,
        metadata={
            "type": "Attribute",
        },
    )
    i: StOnOffStyleType = field(
        default=StOnOffStyleType.DEF,
        metadata={
            "type": "Attribute",
        },
    )
