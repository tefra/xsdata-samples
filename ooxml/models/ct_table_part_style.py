from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_style_cell_style import CtTableStyleCellStyle
from ooxml.models.ct_table_style_text_style import CtTableStyleTextStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTablePartStyle:
    class Meta:
        name = "CT_TablePartStyle"

    tc_tx_style: CtTableStyleTextStyle | None = field(
        default=None,
        metadata={
            "name": "tcTxStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    tc_style: CtTableStyleCellStyle | None = field(
        default=None,
        metadata={
            "name": "tcStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
