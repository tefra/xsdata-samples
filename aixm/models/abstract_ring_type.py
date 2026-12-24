from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_curve_type import AbstractCurveType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractRingType(AbstractCurveType):
    pass
