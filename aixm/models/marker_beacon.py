from __future__ import annotations

from dataclasses import dataclass

from aixm.models.marker_beacon_type import MarkerBeaconType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkerBeacon(MarkerBeaconType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
