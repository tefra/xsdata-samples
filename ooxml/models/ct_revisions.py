from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_revision_auto_formatting import CtRevisionAutoFormatting
from ooxml.models.ct_revision_cell_change import CtRevisionCellChange
from ooxml.models.ct_revision_comment import CtRevisionComment
from ooxml.models.ct_revision_conflict import CtRevisionConflict
from ooxml.models.ct_revision_custom_view import CtRevisionCustomView
from ooxml.models.ct_revision_defined_name import CtRevisionDefinedName
from ooxml.models.ct_revision_formatting import CtRevisionFormatting
from ooxml.models.ct_revision_insert_sheet import CtRevisionInsertSheet
from ooxml.models.ct_revision_move import CtRevisionMove
from ooxml.models.ct_revision_query_table_field import (
    CtRevisionQueryTableField,
)
from ooxml.models.ct_revision_row_column import CtRevisionRowColumn
from ooxml.models.ct_revision_sheet_rename import CtRevisionSheetRename

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisions:
    class Meta:
        name = "CT_Revisions"

    choice: list[
        CtRevisionRowColumn
        | CtRevisionMove
        | CtRevisionCustomView
        | CtRevisionSheetRename
        | CtRevisionInsertSheet
        | CtRevisionCellChange
        | CtRevisionFormatting
        | CtRevisionAutoFormatting
        | CtRevisionDefinedName
        | CtRevisionComment
        | CtRevisionQueryTableField
        | CtRevisionConflict
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "rrc",
                    "type": CtRevisionRowColumn,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rm",
                    "type": CtRevisionMove,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rcv",
                    "type": CtRevisionCustomView,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rsnm",
                    "type": CtRevisionSheetRename,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "ris",
                    "type": CtRevisionInsertSheet,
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
                {
                    "name": "raf",
                    "type": CtRevisionAutoFormatting,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rdn",
                    "type": CtRevisionDefinedName,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rcmt",
                    "type": CtRevisionComment,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rqt",
                    "type": CtRevisionQueryTableField,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "rcft",
                    "type": CtRevisionConflict,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
        },
    )
