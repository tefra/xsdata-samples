from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.unary_linalg_class import (
    UnaryLinalgType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Determinant(UnaryLinalgType):
    class Meta:
        name = "determinant"
        namespace = "http://www.w3.org/1998/Math/MathML"
