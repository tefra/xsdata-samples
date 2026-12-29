from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_border import StBorder
from ooxml.models.st_hex_color_auto import StHexColorAuto
from ooxml.models.st_on_off1 import StOnOff1
from ooxml.models.st_theme_color import StThemeColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtBorder1:
    class Meta:
        name = "CT_Border"

    val: StBorder = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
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
    sz: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    space: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    shadow: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    frame: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
