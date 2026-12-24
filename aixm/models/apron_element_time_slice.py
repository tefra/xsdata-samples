from __future__ import annotations

from dataclasses import dataclass

from aixm.models.apron_element_time_slice_type import ApronElementTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronElementTimeSlice(ApronElementTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
