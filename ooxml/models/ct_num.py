from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_num_lvl import CtNumLvl

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtNum:
    class Meta:
        name = "CT_Num"

    abstract_num_id: CtDecimalNumber = field(
        metadata={
            "name": "abstractNumId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    lvl_override: list[CtNumLvl] = field(
        default_factory=list,
        metadata={
            "name": "lvlOverride",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "max_occurs": 9,
        },
    )
    num_id: int = field(
        metadata={
            "name": "numId",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
