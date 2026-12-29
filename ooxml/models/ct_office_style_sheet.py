from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_base_styles import CtBaseStyles
from ooxml.models.ct_color_scheme_list import CtColorSchemeList
from ooxml.models.ct_custom_color_list import CtCustomColorList
from ooxml.models.ct_object_style_defaults import CtObjectStyleDefaults
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtOfficeStyleSheet:
    class Meta:
        name = "CT_OfficeStyleSheet"

    theme_elements: CtBaseStyles = field(
        metadata={
            "name": "themeElements",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    object_defaults: CtObjectStyleDefaults | None = field(
        default=None,
        metadata={
            "name": "objectDefaults",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    extra_clr_scheme_lst: CtColorSchemeList | None = field(
        default=None,
        metadata={
            "name": "extraClrSchemeLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    cust_clr_lst: CtCustomColorList | None = field(
        default=None,
        metadata={
            "name": "custClrLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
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
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
