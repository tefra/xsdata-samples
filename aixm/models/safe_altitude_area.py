from __future__ import annotations

from dataclasses import dataclass

from aixm.models.safe_altitude_area_type import SafeAltitudeAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SafeAltitudeArea(SafeAltitudeAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
