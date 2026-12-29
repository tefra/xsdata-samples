from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_style_2 import CtTableStyle2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableStyles:
    class Meta:
        name = "CT_TableStyles"

    table_style: list[CtTableStyle2] = field(
        default_factory=list,
        metadata={
            "name": "tableStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    default_table_style: str | None = field(
        default=None,
        metadata={
            "name": "defaultTableStyle",
            "type": "Attribute",
        },
    )
    default_pivot_style: str | None = field(
        default=None,
        metadata={
            "name": "defaultPivotStyle",
            "type": "Attribute",
        },
    )
