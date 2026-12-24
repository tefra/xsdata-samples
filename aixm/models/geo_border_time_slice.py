from __future__ import annotations

from dataclasses import dataclass

from aixm.models.geo_border_time_slice_type import GeoBorderTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GeoBorderTimeSlice(GeoBorderTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
