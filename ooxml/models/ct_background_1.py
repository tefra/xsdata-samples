from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_drawing_3 import CtDrawing3
from ooxml.models.st_hex_color_auto import StHexColorAuto
from ooxml.models.st_theme_color import StThemeColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtBackground1:
    class Meta:
        name = "CT_Background"

    schemas_microsoft_com_vml_element_or_schemas_microsoft_com_office_office_element: list[
        object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": (
                        "urn:schemas-microsoft-com:vml urn:schemas-microsoft-"
                        "com:office:office"
                    ),
                },
            ),
        },
    )
    drawing: CtDrawing3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    color: StHexColorAuto | bytes = field(
        default=StHexColorAuto.AUTO,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 3,
            "format": "base16",
        },
    )
    theme_color: StThemeColor | None = field(
        default=None,
        metadata={
            "name": "themeColor",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    theme_tint: bytes | None = field(
        default=None,
        metadata={
            "name": "themeTint",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 1,
            "format": "base16",
        },
    )
    theme_shade: bytes | None = field(
        default=None,
        metadata={
            "name": "themeShade",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 1,
            "format": "base16",
        },
    )
