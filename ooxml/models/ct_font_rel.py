from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFontRel(CtRel2):
    class Meta:
        name = "CT_FontRel"

    font_key: str | None = field(
        default=None,
        metadata={
            "name": "fontKey",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        },
    )
    subsetted: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
