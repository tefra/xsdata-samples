from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMetadataType:
    class Meta:
        name = "CT_MetadataType"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    min_supported_version: int = field(
        metadata={
            "name": "minSupportedVersion",
            "type": "Attribute",
        }
    )
    ghost_row: bool = field(
        default=False,
        metadata={
            "name": "ghostRow",
            "type": "Attribute",
        },
    )
    ghost_col: bool = field(
        default=False,
        metadata={
            "name": "ghostCol",
            "type": "Attribute",
        },
    )
    edit: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    delete: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    copy: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    paste_all: bool = field(
        default=False,
        metadata={
            "name": "pasteAll",
            "type": "Attribute",
        },
    )
    paste_formulas: bool = field(
        default=False,
        metadata={
            "name": "pasteFormulas",
            "type": "Attribute",
        },
    )
    paste_values: bool = field(
        default=False,
        metadata={
            "name": "pasteValues",
            "type": "Attribute",
        },
    )
    paste_formats: bool = field(
        default=False,
        metadata={
            "name": "pasteFormats",
            "type": "Attribute",
        },
    )
    paste_comments: bool = field(
        default=False,
        metadata={
            "name": "pasteComments",
            "type": "Attribute",
        },
    )
    paste_data_validation: bool = field(
        default=False,
        metadata={
            "name": "pasteDataValidation",
            "type": "Attribute",
        },
    )
    paste_borders: bool = field(
        default=False,
        metadata={
            "name": "pasteBorders",
            "type": "Attribute",
        },
    )
    paste_col_widths: bool = field(
        default=False,
        metadata={
            "name": "pasteColWidths",
            "type": "Attribute",
        },
    )
    paste_number_formats: bool = field(
        default=False,
        metadata={
            "name": "pasteNumberFormats",
            "type": "Attribute",
        },
    )
    merge: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    split_first: bool = field(
        default=False,
        metadata={
            "name": "splitFirst",
            "type": "Attribute",
        },
    )
    split_all: bool = field(
        default=False,
        metadata={
            "name": "splitAll",
            "type": "Attribute",
        },
    )
    row_col_shift: bool = field(
        default=False,
        metadata={
            "name": "rowColShift",
            "type": "Attribute",
        },
    )
    clear_all: bool = field(
        default=False,
        metadata={
            "name": "clearAll",
            "type": "Attribute",
        },
    )
    clear_formats: bool = field(
        default=False,
        metadata={
            "name": "clearFormats",
            "type": "Attribute",
        },
    )
    clear_contents: bool = field(
        default=False,
        metadata={
            "name": "clearContents",
            "type": "Attribute",
        },
    )
    clear_comments: bool = field(
        default=False,
        metadata={
            "name": "clearComments",
            "type": "Attribute",
        },
    )
    assign: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    coerce: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    adjust: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    cell_meta: bool = field(
        default=False,
        metadata={
            "name": "cellMeta",
            "type": "Attribute",
        },
    )
