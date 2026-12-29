from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_column import CtTableColumn

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableColumns:
    class Meta:
        name = "CT_TableColumns"

    table_column: list[CtTableColumn] = field(
        default_factory=list,
        metadata={
            "name": "tableColumn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
