from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_on_off_1 import CtOnOff1
from ooxml.models.ct_spacing_rule import CtSpacingRule
from ooxml.models.ct_un_signed_integer import CtUnSignedInteger
from ooxml.models.ct_yalign import CtYalign

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtEqArrPr:
    class Meta:
        name = "CT_EqArrPr"

    base_jc: CtYalign | None = field(
        default=None,
        metadata={
            "name": "baseJc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    max_dist: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "maxDist",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    obj_dist: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "objDist",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    r_sp_rule: CtSpacingRule | None = field(
        default=None,
        metadata={
            "name": "rSpRule",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    r_sp: CtUnSignedInteger | None = field(
        default=None,
        metadata={
            "name": "rSp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    ctrl_pr: CtCtrlPr | None = field(
        default=None,
        metadata={
            "name": "ctrlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
