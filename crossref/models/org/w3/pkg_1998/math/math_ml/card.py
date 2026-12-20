from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.unary_set_class import (
    UnarySetType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Card(UnarySetType):
    class Meta:
        name = "card"
        namespace = "http://www.w3.org/1998/Math/MathML"
