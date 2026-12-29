from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionAutoFormatting:
    class Meta:
        name = "CT_RevisionAutoFormatting"

    sheet_id: int = field(
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        }
    )
    auto_format_id: int | None = field(
        default=None,
        metadata={
            "name": "autoFormatId",
            "type": "Attribute",
        },
    )
    apply_number_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyNumberFormats",
            "type": "Attribute",
        },
    )
    apply_border_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyBorderFormats",
            "type": "Attribute",
        },
    )
    apply_font_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyFontFormats",
            "type": "Attribute",
        },
    )
    apply_pattern_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyPatternFormats",
            "type": "Attribute",
        },
    )
    apply_alignment_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyAlignmentFormats",
            "type": "Attribute",
        },
    )
    apply_width_height_formats: bool | None = field(
        default=None,
        metadata={
            "name": "applyWidthHeightFormats",
            "type": "Attribute",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
