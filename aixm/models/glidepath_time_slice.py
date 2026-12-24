from __future__ import annotations

from dataclasses import dataclass

from aixm.models.glidepath_time_slice_type import GlidepathTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GlidepathTimeSlice(GlidepathTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
