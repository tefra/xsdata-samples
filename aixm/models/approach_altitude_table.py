from __future__ import annotations

from dataclasses import dataclass

from aixm.models.approach_altitude_table_type import ApproachAltitudeTableType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachAltitudeTable(ApproachAltitudeTableType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
