from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_hex_color_auto import StHexColorAuto
from ooxml.models.st_theme_color import StThemeColor
from ooxml.models.st_underline import StUnderline

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtUnderline:
    class Meta:
        name = "CT_Underline"

    val: StUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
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
