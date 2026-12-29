from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtLocation:
    class Meta:
        name = "CT_Location"

    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    first_header_row: int = field(
        metadata={
            "name": "firstHeaderRow",
            "type": "Attribute",
        }
    )
    first_data_row: int = field(
        metadata={
            "name": "firstDataRow",
            "type": "Attribute",
        }
    )
    first_data_col: int = field(
        metadata={
            "name": "firstDataCol",
            "type": "Attribute",
        }
    )
    row_page_count: int = field(
        default=0,
        metadata={
            "name": "rowPageCount",
            "type": "Attribute",
        },
    )
    col_page_count: int = field(
        default=0,
        metadata={
            "name": "colPageCount",
            "type": "Attribute",
        },
    )
