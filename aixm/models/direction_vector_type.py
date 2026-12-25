from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.angle_type import AngleType
from aixm.models.vector import Vector

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DirectionVectorType:
    """
    Direction vectors are specified by providing components of a vector.
    """

    vector_or_horizontal_angle_or_vertical_angle: list[
        Vector
        | DirectionVectorType.HorizontalAngle
        | DirectionVectorType.VerticalAngle
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "vector",
                    "type": Vector,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "horizontalAngle",
                    "type": ForwardRef("DirectionVectorType.HorizontalAngle"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "verticalAngle",
                    "type": ForwardRef("DirectionVectorType.VerticalAngle"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class HorizontalAngle(AngleType):
        pass

    @dataclass(kw_only=True)
    class VerticalAngle(AngleType):
        pass
