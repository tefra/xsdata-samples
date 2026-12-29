from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell_alignment import CtCellAlignment
from ooxml.models.ct_cell_protection import CtCellProtection
from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtXf:
    class Meta:
        name = "CT_Xf"

    alignment: CtCellAlignment | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    protection: CtCellProtection | None = field(
        default=None,
        metadata={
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
    num_fmt_id: int | None = field(
        default=None,
        metadata={
            "name": "numFmtId",
            "type": "Attribute",
        },
    )
    font_id: int | None = field(
        default=None,
        metadata={
            "name": "fontId",
            "type": "Attribute",
        },
    )
    fill_id: int | None = field(
        default=None,
        metadata={
            "name": "fillId",
            "type": "Attribute",
        },
    )
    border_id: int | None = field(
        default=None,
        metadata={
            "name": "borderId",
            "type": "Attribute",
        },
    )
    xf_id: int | None = field(
        default=None,
        metadata={
            "name": "xfId",
            "type": "Attribute",
        },
    )
    quote_prefix: bool = field(
        default=False,
        metadata={
            "name": "quotePrefix",
            "type": "Attribute",
        },
    )
    pivot_button: bool = field(
        default=False,
        metadata={
            "name": "pivotButton",
            "type": "Attribute",
        },
    )
    apply_number_format: bool | None = field(
        default=None,
        metadata={
            "name": "applyNumberFormat",
            "type": "Attribute",
        },
    )
    apply_font: bool | None = field(
        default=None,
        metadata={
            "name": "applyFont",
            "type": "Attribute",
        },
    )
    apply_fill: bool | None = field(
        default=None,
        metadata={
            "name": "applyFill",
            "type": "Attribute",
        },
    )
    apply_border: bool | None = field(
        default=None,
        metadata={
            "name": "applyBorder",
            "type": "Attribute",
        },
    )
    apply_alignment: bool | None = field(
        default=None,
        metadata={
            "name": "applyAlignment",
            "type": "Attribute",
        },
    )
    apply_protection: bool | None = field(
        default=None,
        metadata={
            "name": "applyProtection",
            "type": "Attribute",
        },
    )
