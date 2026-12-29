from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheetProtection:
    class Meta:
        name = "CT_SheetProtection"

    password: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 2,
            "format": "base16",
        },
    )
    algorithm_name: str | None = field(
        default=None,
        metadata={
            "name": "algorithmName",
            "type": "Attribute",
        },
    )
    hash_value: bytes | None = field(
        default=None,
        metadata={
            "name": "hashValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    salt_value: bytes | None = field(
        default=None,
        metadata={
            "name": "saltValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    spin_count: int | None = field(
        default=None,
        metadata={
            "name": "spinCount",
            "type": "Attribute",
        },
    )
    sheet: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    objects: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    scenarios: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    format_cells: bool = field(
        default=True,
        metadata={
            "name": "formatCells",
            "type": "Attribute",
        },
    )
    format_columns: bool = field(
        default=True,
        metadata={
            "name": "formatColumns",
            "type": "Attribute",
        },
    )
    format_rows: bool = field(
        default=True,
        metadata={
            "name": "formatRows",
            "type": "Attribute",
        },
    )
    insert_columns: bool = field(
        default=True,
        metadata={
            "name": "insertColumns",
            "type": "Attribute",
        },
    )
    insert_rows: bool = field(
        default=True,
        metadata={
            "name": "insertRows",
            "type": "Attribute",
        },
    )
    insert_hyperlinks: bool = field(
        default=True,
        metadata={
            "name": "insertHyperlinks",
            "type": "Attribute",
        },
    )
    delete_columns: bool = field(
        default=True,
        metadata={
            "name": "deleteColumns",
            "type": "Attribute",
        },
    )
    delete_rows: bool = field(
        default=True,
        metadata={
            "name": "deleteRows",
            "type": "Attribute",
        },
    )
    select_locked_cells: bool = field(
        default=False,
        metadata={
            "name": "selectLockedCells",
            "type": "Attribute",
        },
    )
    sort: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    auto_filter: bool = field(
        default=True,
        metadata={
            "name": "autoFilter",
            "type": "Attribute",
        },
    )
    pivot_tables: bool = field(
        default=True,
        metadata={
            "name": "pivotTables",
            "type": "Attribute",
        },
    )
    select_unlocked_cells: bool = field(
        default=False,
        metadata={
            "name": "selectUnlockedCells",
            "type": "Attribute",
        },
    )
