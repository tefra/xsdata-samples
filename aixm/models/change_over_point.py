from __future__ import annotations

from dataclasses import dataclass

from aixm.models.change_over_point_type import ChangeOverPointType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ChangeOverPoint(ChangeOverPointType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
