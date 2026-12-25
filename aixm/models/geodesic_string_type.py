from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_curve_segment_type import AbstractCurveSegmentType
from aixm.models.curve_interpolation_type import CurveInterpolationType
from aixm.models.point_property import PointProperty
from aixm.models.pos import Pos
from aixm.models.pos_list import PosList

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeodesicStringType(AbstractCurveSegmentType):
    pos_list_or_pos_or_point_property: list[PosList | Pos | PointProperty] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "posList",
                        "type": PosList,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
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
                ),
                "min_occurs": 1,
            },
        )
    )
    interpolation: CurveInterpolationType = field(
        init=False,
        default=CurveInterpolationType.GEODESIC,
        metadata={
            "type": "Attribute",
        },
    )
