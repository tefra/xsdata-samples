from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.length_type import LengthType
from aixm.models.line_string_segment_array_property_type import (
    LineStringSegmentArrayPropertyType,
)
from aixm.models.point_property import PointProperty
from aixm.models.pos import Pos
from aixm.models.pos_list import PosList
from aixm.models.surface_type_1 import SurfaceType1

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TinType(SurfaceType1):
    stop_lines: list[LineStringSegmentArrayPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "stopLines",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    break_lines: list[LineStringSegmentArrayPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "breakLines",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    max_length: LengthType = field(
        metadata={
            "name": "maxLength",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    control_point: TinType.ControlPoint = field(
        metadata={
            "name": "controlPoint",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )

    @dataclass(kw_only=True)
    class ControlPoint:
        pos_list_or_pos_or_point_property: list[
            PosList | Pos | PointProperty
        ] = field(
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
