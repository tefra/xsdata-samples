from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_revision_cell_change import CtRevisionCellChange
from ooxml.models.ct_revision_formatting import CtRevisionFormatting
from ooxml.models.ct_undo_info import CtUndoInfo
from ooxml.models.st_rw_col_action_type import StRwColActionType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionRowColumn:
    class Meta:
        name = "CT_RevisionRowColumn"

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
    s_id: int = field(
        metadata={
            "name": "sId",
            "type": "Attribute",
        }
    )
    eol: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    action: StRwColActionType = field(
        metadata={
            "type": "Attribute",
        }
    )
    edge: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
