from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.nary_arith_class import (
    NaryArithType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Times(NaryArithType):
    class Meta:
        name = "times"
        namespace = "http://www.w3.org/1998/Math/MathML"
