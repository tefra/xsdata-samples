from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtLvlLegacy:
    class Meta:
        name = "CT_LvlLegacy"

    legacy: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    legacy_space: int | str | None = field(
        default=None,
        metadata={
            "name": "legacySpace",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    legacy_indent: int | str | None = field(
        default=None,
        metadata={
            "name": "legacyIndent",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
