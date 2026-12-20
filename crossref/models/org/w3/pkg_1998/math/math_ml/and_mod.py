from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.nary_logical_class import (
    NaryLogicalType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class And(NaryLogicalType):
    class Meta:
        name = "and"
        namespace = "http://www.w3.org/1998/Math/MathML"
