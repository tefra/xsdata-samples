from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.presentation_expression import (
    PresentationExpression,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class MalignExpression(PresentationExpression):
    class Meta:
        namespace = "http://www.w3.org/1998/Math/MathML"
