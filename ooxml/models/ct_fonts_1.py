from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_hint import StHint
from ooxml.models.st_theme import StTheme

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFonts1:
    class Meta:
        name = "CT_Fonts"

    hint: StHint | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ascii: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h_ansi: str | None = field(
        default=None,
        metadata={
            "name": "hAnsi",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    east_asia: str | None = field(
        default=None,
        metadata={
            "name": "eastAsia",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    cs: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ascii_theme: StTheme | None = field(
        default=None,
        metadata={
            "name": "asciiTheme",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h_ansi_theme: StTheme | None = field(
        default=None,
        metadata={
            "name": "hAnsiTheme",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    east_asia_theme: StTheme | None = field(
        default=None,
        metadata={
            "name": "eastAsiaTheme",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    cstheme: StTheme | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
