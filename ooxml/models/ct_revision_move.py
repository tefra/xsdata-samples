from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_revision_cell_change import CtRevisionCellChange
from ooxml.models.ct_revision_formatting import CtRevisionFormatting
from ooxml.models.ct_undo_info import CtUndoInfo

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionMove:
    class Meta:
        name = "CT_RevisionMove"

    undo_or_rcc_or_rfmt: list[
        CtUndoInfo | CtRevisionCellChange | CtRevisionFormatting
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "undo",
                    "type": CtUndoInfo,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rcc",
                    "type": CtRevisionCellChange,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rfmt",
                    "type": CtRevisionFormatting,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
        },
    )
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
    source: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    destination: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    source_sheet_id: int = field(
        default=0,
        metadata={
            "name": "sourceSheetId",
            "type": "Attribute",
        },
    )
