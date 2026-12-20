from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.constant_set_class import (
    ConstantSetType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Naturalnumbers(ConstantSetType):
    class Meta:
        name = "naturalnumbers"
        namespace = "http://www.w3.org/1998/Math/MathML"
