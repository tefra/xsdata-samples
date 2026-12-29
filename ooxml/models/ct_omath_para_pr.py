from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_omath_jc import CtOmathJc

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtOmathParaPr:
    class Meta:
        name = "CT_OMathParaPr"

    jc: CtOmathJc | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
