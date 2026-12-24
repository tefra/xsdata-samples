from __future__ import annotations

from dataclasses import dataclass

from aixm.models.point_type_2 import PointType2

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Point2(PointType2):
    class Meta:
        name = "Point"
        namespace = "http://www.aixm.aero/schema/5.1.1"
