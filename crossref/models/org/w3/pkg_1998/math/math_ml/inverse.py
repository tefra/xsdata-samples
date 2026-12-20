from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.unary_functional_class import (
    UnaryFunctionalType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Inverse(UnaryFunctionalType):
    class Meta:
        name = "inverse"
        namespace = "http://www.w3.org/1998/Math/MathML"
