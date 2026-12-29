from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDefinedName:
    class Meta:
        name = "CT_DefinedName"

    value: str = field()
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    comment: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    custom_menu: str | None = field(
        default=None,
        metadata={
            "name": "customMenu",
            "type": "Attribute",
        },
    )
    description: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    help: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    status_bar: str | None = field(
        default=None,
        metadata={
            "name": "statusBar",
            "type": "Attribute",
        },
    )
    local_sheet_id: int | None = field(
        default=None,
        metadata={
            "name": "localSheetId",
            "type": "Attribute",
        },
    )
    hidden: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    function: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    vb_procedure: bool = field(
        default=False,
        metadata={
            "name": "vbProcedure",
            "type": "Attribute",
        },
    )
    xlm: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    function_group_id: int | None = field(
        default=None,
        metadata={
            "name": "functionGroupId",
            "type": "Attribute",
        },
    )
    shortcut_key: str | None = field(
        default=None,
        metadata={
            "name": "shortcutKey",
            "type": "Attribute",
        },
    )
    publish_to_server: bool = field(
        default=False,
        metadata={
            "name": "publishToServer",
            "type": "Attribute",
        },
    )
    workbook_parameter: bool = field(
        default=False,
        metadata={
            "name": "workbookParameter",
            "type": "Attribute",
        },
    )
