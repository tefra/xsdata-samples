from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_char import CtChar
from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_on_off_1 import CtOnOff1
from ooxml.models.ct_shp import CtShp

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtDpr:
    class Meta:
        name = "CT_DPr"

    beg_chr: CtChar | None = field(
        default=None,
        metadata={
            "name": "begChr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    sep_chr: CtChar | None = field(
        default=None,
        metadata={
            "name": "sepChr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    end_chr: CtChar | None = field(
        default=None,
        metadata={
            "name": "endChr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    grow: CtOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    shp: CtShp | None = field(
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
