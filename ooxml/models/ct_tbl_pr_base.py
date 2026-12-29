from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_jc_table import CtJcTable
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_shd import CtShd
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_tbl_borders import CtTblBorders
from ooxml.models.ct_tbl_cell_mar import CtTblCellMar
from ooxml.models.ct_tbl_layout_type import CtTblLayoutType
from ooxml.models.ct_tbl_look import CtTblLook
from ooxml.models.ct_tbl_overlap import CtTblOverlap
from ooxml.models.ct_tbl_ppr import CtTblPpr
from ooxml.models.ct_tbl_width import CtTblWidth

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblPrBase:
    class Meta:
        name = "CT_TblPrBase"

    tbl_style: CtString2 | None = field(
        default=None,
        metadata={
            "name": "tblStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tblp_pr: CtTblPpr | None = field(
        default=None,
        metadata={
            "name": "tblpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_overlap: CtTblOverlap | None = field(
        default=None,
        metadata={
            "name": "tblOverlap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    bidi_visual: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "bidiVisual",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_style_row_band_size: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "tblStyleRowBandSize",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_style_col_band_size: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "tblStyleColBandSize",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_w: CtTblWidth | None = field(
        default=None,
        metadata={
            "name": "tblW",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    jc: CtJcTable | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_cell_spacing: CtTblWidth | None = field(
        default=None,
        metadata={
            "name": "tblCellSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_ind: CtTblWidth | None = field(
        default=None,
        metadata={
            "name": "tblInd",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_borders: CtTblBorders | None = field(
        default=None,
        metadata={
            "name": "tblBorders",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    shd: CtShd | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_layout: CtTblLayoutType | None = field(
        default=None,
        metadata={
            "name": "tblLayout",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_cell_mar: CtTblCellMar | None = field(
        default=None,
        metadata={
            "name": "tblCellMar",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_look: CtTblLook | None = field(
        default=None,
        metadata={
            "name": "tblLook",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_caption: CtString2 | None = field(
        default=None,
        metadata={
            "name": "tblCaption",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_description: CtString2 | None = field(
        default=None,
        metadata={
            "name": "tblDescription",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
