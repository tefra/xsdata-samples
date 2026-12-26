from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_curve_type import AbstractCurveType
from siri.models.point_property import PointProperty
from siri.models.pos import Pos
from siri.models.pos_list import PosList

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class LineStringType(AbstractCurveType):
    pos_or_point_property_or_pos_list: list[Pos | PointProperty | PosList] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "pos",
                        "type": Pos,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "pointProperty",
                        "type": PointProperty,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "posList",
                        "type": PosList,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
