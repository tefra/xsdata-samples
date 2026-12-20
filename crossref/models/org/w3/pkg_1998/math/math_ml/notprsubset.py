from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.binary_set_class import (
    BinarySetType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Notprsubset(BinarySetType):
    class Meta:
        name = "notprsubset"
        namespace = "http://www.w3.org/1998/Math/MathML"
