from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.nary_linalg_class import (
    NaryLinalgType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Selector(NaryLinalgType):
    class Meta:
        name = "selector"
        namespace = "http://www.w3.org/1998/Math/MathML"
