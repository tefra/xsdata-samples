from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_integer2 import CtInteger2

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtOmathArgPr:
    class Meta:
        name = "CT_OMathArgPr"

    arg_sz: CtInteger2 | None = field(
        default=None,
        metadata={
            "name": "argSz",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
