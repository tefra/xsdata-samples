from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_curve_segment_type import AbstractCurveSegmentType
from aixm.models.coordinates import Coordinates
from aixm.models.curve_interpolation_type import CurveInterpolationType
from aixm.models.point_property import PointProperty
from aixm.models.point_rep import PointRep
from aixm.models.pos import Pos
from aixm.models.pos_list import PosList
from aixm.models.vector_type import VectorType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ArcStringByBulgeType(AbstractCurveSegmentType):
    choice: list[Pos | PointProperty | PointRep | PosList | Coordinates] = (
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
                        "name": "pointRep",
                        "type": PointRep,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "posList",
                        "type": PosList,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "coordinates",
                        "type": Coordinates,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
    bulge: list[float] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    normal: list[VectorType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    interpolation: CurveInterpolationType = field(
        init=False,
        default=CurveInterpolationType.CIRCULAR_ARC2_POINT_WITH_BULGE,
        metadata={
            "type": "Attribute",
        },
    )
    num_arc: int | None = field(
        default=None,
        metadata={
            "name": "numArc",
            "type": "Attribute",
        },
    )
