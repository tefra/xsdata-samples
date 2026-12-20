from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.partialdiff_class import (
    PartialdiffType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Partialdiff(PartialdiffType):
    class Meta:
        name = "partialdiff"
        namespace = "http://www.w3.org/1998/Math/MathML"
