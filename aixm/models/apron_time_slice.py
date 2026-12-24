from __future__ import annotations

from dataclasses import dataclass

from aixm.models.apron_time_slice_type import ApronTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronTimeSlice(ApronTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
