from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_hex_color_auto import StHexColorAuto
from ooxml.models.st_theme_color import StThemeColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtColor2:
    class Meta:
        name = "CT_Color"

    val: StHexColorAuto | bytes = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 3,
            "format": "base16",
        }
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
