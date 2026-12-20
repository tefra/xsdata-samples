from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.nary_stats_class import (
    NaryStatsType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Variance(NaryStatsType):
    class Meta:
        name = "variance"
        namespace = "http://www.w3.org/1998/Math/MathML"
