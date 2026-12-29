from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_style_element import CtTableStyleElement

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableStyle2:
    class Meta:
        name = "CT_TableStyle"

    table_style_element: list[CtTableStyleElement] = field(
        default_factory=list,
        metadata={
            "name": "tableStyleElement",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    pivot: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    table: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
