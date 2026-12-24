from __future__ import annotations

from dataclasses import dataclass

from aixm.models.elevated_point_type import ElevatedPointType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ElevatedPoint(ElevatedPointType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
