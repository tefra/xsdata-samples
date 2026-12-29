from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_hex_color_auto import StHexColorAuto
from ooxml.models.st_shd import StShd
from ooxml.models.st_theme_color import StThemeColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtShd:
    class Meta:
        name = "CT_Shd"

    val: StShd = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    color: StHexColorAuto | bytes | None = field(
        default=None,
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
    fill: StHexColorAuto | bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 3,
            "format": "base16",
        },
    )
    theme_fill: StThemeColor | None = field(
        default=None,
        metadata={
            "name": "themeFill",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    theme_fill_tint: bytes | None = field(
        default=None,
        metadata={
            "name": "themeFillTint",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 1,
            "format": "base16",
        },
    )
    theme_fill_shade: bytes | None = field(
        default=None,
        metadata={
            "name": "themeFillShade",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 1,
            "format": "base16",
        },
    )
