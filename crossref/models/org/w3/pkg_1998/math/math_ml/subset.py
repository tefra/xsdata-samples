from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.nary_set_reln_class import (
    NarySetRelnType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Subset(NarySetRelnType):
    class Meta:
        name = "subset"
        namespace = "http://www.w3.org/1998/Math/MathML"
