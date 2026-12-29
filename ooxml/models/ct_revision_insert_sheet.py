from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionInsertSheet:
    class Meta:
        name = "CT_RevisionInsertSheet"

    r_id: int = field(
        metadata={
            "name": "rId",
            "type": "Attribute",
        }
    )
    ua: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    ra: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    sheet_id: int = field(
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    sheet_position: int = field(
        metadata={
            "name": "sheetPosition",
            "type": "Attribute",
        }
    )
