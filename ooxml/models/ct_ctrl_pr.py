from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_math_ctrl_del import CtMathCtrlDel
from ooxml.models.ct_math_ctrl_ins import CtMathCtrlIns
from ooxml.models.ct_rpr_2 import CtRpr2

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtCtrlPr:
    class Meta:
        name = "CT_CtrlPr"

    r_pr_or_ins_or_del: CtRpr2 | CtMathCtrlIns | CtMathCtrlDel | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "rPr",
                    "type": CtRpr2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": CtMathCtrlIns,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": CtMathCtrlDel,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
