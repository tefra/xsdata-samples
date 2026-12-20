from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.differential_operator_class import (
    DifferentialOperatorType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Diff(DifferentialOperatorType):
    class Meta:
        name = "diff"
        namespace = "http://www.w3.org/1998/Math/MathML"
