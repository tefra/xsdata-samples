from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_revision_action import StRevisionAction

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionComment:
    class Meta:
        name = "CT_RevisionComment"

    sheet_id: int = field(
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        }
    )
    cell: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    guid: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
    action: StRevisionAction = field(
        default=StRevisionAction.ADD,
        metadata={
            "type": "Attribute",
        },
    )
    always_show: bool = field(
        default=False,
        metadata={
            "name": "alwaysShow",
            "type": "Attribute",
        },
    )
    old: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    hidden_row: bool = field(
        default=False,
        metadata={
            "name": "hiddenRow",
            "type": "Attribute",
        },
    )
    hidden_column: bool = field(
        default=False,
        metadata={
            "name": "hiddenColumn",
            "type": "Attribute",
        },
    )
    author: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    old_length: int = field(
        default=0,
        metadata={
            "name": "oldLength",
            "type": "Attribute",
        },
    )
    new_length: int = field(
        default=0,
        metadata={
            "name": "newLength",
            "type": "Attribute",
        },
    )
