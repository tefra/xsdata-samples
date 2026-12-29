from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheetFormatPr:
    class Meta:
        name = "CT_SheetFormatPr"

    base_col_width: int = field(
        default=8,
        metadata={
            "name": "baseColWidth",
            "type": "Attribute",
        },
    )
    default_col_width: float | None = field(
        default=None,
        metadata={
            "name": "defaultColWidth",
            "type": "Attribute",
        },
    )
    default_row_height: float = field(
        metadata={
            "name": "defaultRowHeight",
            "type": "Attribute",
        }
    )
    custom_height: bool = field(
        default=False,
        metadata={
            "name": "customHeight",
            "type": "Attribute",
        },
    )
    zero_height: bool = field(
        default=False,
        metadata={
            "name": "zeroHeight",
            "type": "Attribute",
        },
    )
    thick_top: bool = field(
        default=False,
        metadata={
            "name": "thickTop",
            "type": "Attribute",
        },
    )
    thick_bottom: bool = field(
        default=False,
        metadata={
            "name": "thickBottom",
            "type": "Attribute",
        },
    )
    outline_level_row: int = field(
        default=0,
        metadata={
            "name": "outlineLevelRow",
            "type": "Attribute",
        },
    )
    outline_level_col: int = field(
        default=0,
        metadata={
            "name": "outlineLevelCol",
            "type": "Attribute",
        },
    )
