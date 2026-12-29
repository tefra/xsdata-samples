from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_external_row import CtExternalRow

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalSheetData:
    class Meta:
        name = "CT_ExternalSheetData"

    row: list[CtExternalRow] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheet_id: int = field(
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        }
    )
    refresh_error: bool = field(
        default=False,
        metadata={
            "name": "refreshError",
            "type": "Attribute",
        },
    )
