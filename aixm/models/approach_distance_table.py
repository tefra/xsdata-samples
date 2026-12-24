from __future__ import annotations

from dataclasses import dataclass

from aixm.models.approach_distance_table_type import ApproachDistanceTableType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachDistanceTable(ApproachDistanceTableType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
