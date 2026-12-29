from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionDefinedName:
    class Meta:
        name = "CT_RevisionDefinedName"

    formula: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    old_formula: str | None = field(
        default=None,
        metadata={
            "name": "oldFormula",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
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
    local_sheet_id: int | None = field(
        default=None,
        metadata={
            "name": "localSheetId",
            "type": "Attribute",
        },
    )
    custom_view: bool = field(
        default=False,
        metadata={
            "name": "customView",
            "type": "Attribute",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    function: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    old_function: bool = field(
        default=False,
        metadata={
            "name": "oldFunction",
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
    old_function_group_id: int | None = field(
        default=None,
        metadata={
            "name": "oldFunctionGroupId",
            "type": "Attribute",
        },
    )
    shortcut_key: int | None = field(
        default=None,
        metadata={
            "name": "shortcutKey",
            "type": "Attribute",
        },
    )
    old_shortcut_key: int | None = field(
        default=None,
        metadata={
            "name": "oldShortcutKey",
            "type": "Attribute",
        },
    )
    hidden: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    old_hidden: bool = field(
        default=False,
        metadata={
            "name": "oldHidden",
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
    old_custom_menu: str | None = field(
        default=None,
        metadata={
            "name": "oldCustomMenu",
            "type": "Attribute",
        },
    )
    description: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    old_description: str | None = field(
        default=None,
        metadata={
            "name": "oldDescription",
            "type": "Attribute",
        },
    )
    help: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    old_help: str | None = field(
        default=None,
        metadata={
            "name": "oldHelp",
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
    old_status_bar: str | None = field(
        default=None,
        metadata={
            "name": "oldStatusBar",
            "type": "Attribute",
        },
    )
    comment: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    old_comment: str | None = field(
        default=None,
        metadata={
            "name": "oldComment",
            "type": "Attribute",
        },
    )
