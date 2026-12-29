from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionQueryTableField:
    class Meta:
        name = "CT_RevisionQueryTableField"

    sheet_id: int = field(
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        }
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    field_id: int = field(
        metadata={
            "name": "fieldId",
            "type": "Attribute",
        }
    )
