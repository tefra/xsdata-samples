from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalDefinedName:
    class Meta:
        name = "CT_ExternalDefinedName"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    refers_to: str | None = field(
        default=None,
        metadata={
            "name": "refersTo",
            "type": "Attribute",
        },
    )
    sheet_id: int | None = field(
        default=None,
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        },
    )
