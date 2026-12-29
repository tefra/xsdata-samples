from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_cnf import CtCnf
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_height import CtHeight
from ooxml.models.ct_jc_table import CtJcTable
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_tbl_width import CtTblWidth

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTrPrBase:
    class Meta:
        name = "CT_TrPrBase"

    choice: list[
        CtCnf
        | CtTrPrBase.DivId
        | CtTrPrBase.GridBefore
        | CtTrPrBase.GridAfter
        | CtTrPrBase.WBefore
        | CtTrPrBase.WAfter
        | CtTrPrBase.CantSplit
        | CtHeight
        | CtTrPrBase.TblHeader
        | CtTrPrBase.TblCellSpacing
        | CtJcTable
        | CtTrPrBase.Hidden
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "cnfStyle",
                    "type": CtCnf,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "divId",
                    "type": ForwardRef("CtTrPrBase.DivId"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "gridBefore",
                    "type": ForwardRef("CtTrPrBase.GridBefore"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "gridAfter",
                    "type": ForwardRef("CtTrPrBase.GridAfter"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "wBefore",
                    "type": ForwardRef("CtTrPrBase.WBefore"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "wAfter",
                    "type": ForwardRef("CtTrPrBase.WAfter"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cantSplit",
                    "type": ForwardRef("CtTrPrBase.CantSplit"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "trHeight",
                    "type": CtHeight,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tblHeader",
                    "type": ForwardRef("CtTrPrBase.TblHeader"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tblCellSpacing",
                    "type": ForwardRef("CtTrPrBase.TblCellSpacing"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "jc",
                    "type": CtJcTable,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hidden",
                    "type": ForwardRef("CtTrPrBase.Hidden"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class DivId(CtDecimalNumber):
        pass

    @dataclass(kw_only=True)
    class GridBefore(CtDecimalNumber):
        pass

    @dataclass(kw_only=True)
    class GridAfter(CtDecimalNumber):
        pass

    @dataclass(kw_only=True)
    class WBefore(CtTblWidth):
        pass

    @dataclass(kw_only=True)
    class WAfter(CtTblWidth):
        pass

    @dataclass(kw_only=True)
    class CantSplit(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class TblHeader(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class TblCellSpacing(CtTblWidth):
        pass

    @dataclass(kw_only=True)
    class Hidden(CtOnOff2):
        pass
