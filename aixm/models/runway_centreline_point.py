from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_centreline_point_type import RunwayCentrelinePointType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayCentrelinePoint(RunwayCentrelinePointType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
