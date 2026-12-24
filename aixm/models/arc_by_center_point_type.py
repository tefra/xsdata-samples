from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_curve_segment_type import AbstractCurveSegmentType
from aixm.models.angle_type import AngleType
from aixm.models.coordinates import Coordinates
from aixm.models.curve_interpolation_type import CurveInterpolationType
from aixm.models.length_type import LengthType
from aixm.models.point_property import PointProperty
from aixm.models.point_rep import PointRep
from aixm.models.pos import Pos
from aixm.models.pos_list import PosList

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ArcByCenterPointType(AbstractCurveSegmentType):
    choice: Pos | PointProperty | PointRep | PosList | Coordinates | None = (
        field(
            default=None,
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
            },
        )
    )
    radius: LengthType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    start_angle: AngleType | None = field(
        default=None,
        metadata={
            "name": "startAngle",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    end_angle: AngleType | None = field(
        default=None,
        metadata={
            "name": "endAngle",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    interpolation: CurveInterpolationType = field(
        init=False,
        default=CurveInterpolationType.CIRCULAR_ARC_CENTER_POINT_WITH_RADIUS,
        metadata={
            "type": "Attribute",
        },
    )
    num_arc: int = field(
        init=False,
        default=1,
        metadata={
            "name": "numArc",
            "type": "Attribute",
            "required": True,
        },
    )
