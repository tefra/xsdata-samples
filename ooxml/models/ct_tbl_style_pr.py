from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ppr_general import CtPprGeneral
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_tbl_pr_base import CtTblPrBase
from ooxml.models.ct_tc_pr import CtTcPr
from ooxml.models.ct_tr_pr import CtTrPr
from ooxml.models.st_tbl_style_override_type import StTblStyleOverrideType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblStylePr:
    class Meta:
        name = "CT_TblStylePr"

    p_pr: CtPprGeneral | None = field(
        default=None,
        metadata={
            "name": "pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    r_pr: CtRpr2 | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_pr: CtTblPrBase | None = field(
        default=None,
        metadata={
            "name": "tblPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tr_pr: CtTrPr | None = field(
        default=None,
        metadata={
            "name": "trPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tc_pr: CtTcPr | None = field(
        default=None,
        metadata={
            "name": "tcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    type_value: StTblStyleOverrideType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
