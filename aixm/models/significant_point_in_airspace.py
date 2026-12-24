from __future__ import annotations

from dataclasses import dataclass

from aixm.models.significant_point_in_airspace_type import (
    SignificantPointInAirspaceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SignificantPointInAirspace(SignificantPointInAirspaceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
