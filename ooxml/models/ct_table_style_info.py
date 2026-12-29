from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableStyleInfo:
    class Meta:
        name = "CT_TableStyleInfo"

    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    show_first_column: bool | None = field(
        default=None,
        metadata={
            "name": "showFirstColumn",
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
    show_row_stripes: bool | None = field(
        default=None,
        metadata={
            "name": "showRowStripes",
            "type": "Attribute",
        },
    )
    show_column_stripes: bool | None = field(
        default=None,
        metadata={
            "name": "showColumnStripes",
            "type": "Attribute",
        },
    )
