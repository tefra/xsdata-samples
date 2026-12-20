from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.binary_linalg_class import (
    BinaryLinalgType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Vectorproduct(BinaryLinalgType):
    class Meta:
        name = "vectorproduct"
        namespace = "http://www.w3.org/1998/Math/MathML"
