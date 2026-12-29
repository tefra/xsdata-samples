from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_mcs import CtMcs
from ooxml.models.ct_on_off_1 import CtOnOff1
from ooxml.models.ct_spacing_rule import CtSpacingRule
from ooxml.models.ct_un_signed_integer import CtUnSignedInteger
from ooxml.models.ct_yalign import CtYalign

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtMpr:
    class Meta:
        name = "CT_MPr"

    base_jc: CtYalign | None = field(
        default=None,
        metadata={
            "name": "baseJc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    plc_hide: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "plcHide",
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
    c_gp_rule: CtSpacingRule | None = field(
        default=None,
        metadata={
            "name": "cGpRule",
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
    c_sp: CtUnSignedInteger | None = field(
        default=None,
        metadata={
            "name": "cSp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    c_gp: CtUnSignedInteger | None = field(
        default=None,
        metadata={
            "name": "cGp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    mcs: CtMcs | None = field(
        default=None,
        metadata={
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
