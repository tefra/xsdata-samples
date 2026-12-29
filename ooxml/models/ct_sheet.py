from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_sheet_state import StSheetState

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheet:
    class Meta:
        name = "CT_Sheet"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    sheet_id: int = field(
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        }
    )
    state: StSheetState = field(
        default=StSheetState.VISIBLE,
        metadata={
            "type": "Attribute",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
