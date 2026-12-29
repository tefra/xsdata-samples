from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_lvl_2 import CtLvl2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtNumLvl:
    class Meta:
        name = "CT_NumLvl"

    start_override: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "startOverride",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lvl: CtLvl2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ilvl: int = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
