from __future__ import annotations

from dataclasses import dataclass

from aixm.models.marker_beacon_time_slice_type import MarkerBeaconTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkerBeaconTimeSlice(MarkerBeaconTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
