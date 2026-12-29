from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cfvo import CtCfvo
from ooxml.models.ct_color_3 import CtColor3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataBar:
    class Meta:
        name = "CT_DataBar"

    cfvo: list[CtCfvo] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )
    color: CtColor3 = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    min_length: int = field(
        default=10,
        metadata={
            "name": "minLength",
            "type": "Attribute",
        },
    )
    max_length: int = field(
        default=90,
        metadata={
            "name": "maxLength",
            "type": "Attribute",
        },
    )
    show_value: bool = field(
        default=True,
        metadata={
            "name": "showValue",
            "type": "Attribute",
        },
    )
