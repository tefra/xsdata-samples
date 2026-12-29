from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_math_pr import CtMathPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class MathPr(CtMathPr):
    class Meta:
        name = "mathPr"
        namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )
