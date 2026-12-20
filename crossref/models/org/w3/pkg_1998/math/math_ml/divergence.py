from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.unary_veccalc_class import (
    UnaryVeccalcType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Divergence(UnaryVeccalcType):
    class Meta:
        name = "divergence"
        namespace = "http://www.w3.org/1998/Math/MathML"
