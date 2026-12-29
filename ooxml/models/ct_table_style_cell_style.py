from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell3_d import CtCell3D
from ooxml.models.ct_fill_properties import CtFillProperties
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference
from ooxml.models.ct_table_cell_border_style import CtTableCellBorderStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableStyleCellStyle:
    class Meta:
        name = "CT_TableStyleCellStyle"

    tc_bdr: CtTableCellBorderStyle | None = field(
        default=None,
        metadata={
            "name": "tcBdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    fill_or_fill_ref: CtFillProperties | CtStyleMatrixReference | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "fill",
                    "type": CtFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "fillRef",
                    "type": CtStyleMatrixReference,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    cell3_d: CtCell3D | None = field(
        default=None,
        metadata={
            "name": "cell3D",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
