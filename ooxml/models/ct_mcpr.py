from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_integer255 import CtInteger255
from ooxml.models.ct_xalign import CtXalign

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtMcpr:
    class Meta:
        name = "CT_MCPr"

    count: CtInteger255 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    mc_jc: CtXalign | None = field(
        default=None,
        metadata={
            "name": "mcJc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
