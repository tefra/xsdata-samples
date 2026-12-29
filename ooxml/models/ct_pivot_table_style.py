from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotTableStyle:
    class Meta:
        name = "CT_PivotTableStyle"

    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    show_row_headers: bool | None = field(
        default=None,
        metadata={
            "name": "showRowHeaders",
            "type": "Attribute",
        },
    )
    show_col_headers: bool | None = field(
        default=None,
        metadata={
            "name": "showColHeaders",
            "type": "Attribute",
        },
    )
    show_row_stripes: bool | None = field(
        default=None,
        metadata={
            "name": "showRowStripes",
            "type": "Attribute",
        },
    )
    show_col_stripes: bool | None = field(
        default=None,
        metadata={
            "name": "showColStripes",
            "type": "Attribute",
        },
    )
    show_last_column: bool | None = field(
        default=None,
        metadata={
            "name": "showLastColumn",
            "type": "Attribute",
        },
    )
