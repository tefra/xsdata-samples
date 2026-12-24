from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.elevated_point import ElevatedPoint
from aixm.models.point_2 import Point2

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PointPropertyType2(AbstractAixmpropertyType):
    class Meta:
        name = "PointPropertyType"

    elevated_point_or_point: ElevatedPoint | Point2 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ElevatedPoint",
                    "type": ElevatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Point",
                    "type": Point2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
            ),
        },
    )
