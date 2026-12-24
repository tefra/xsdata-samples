from __future__ import annotations

from dataclasses import dataclass

from aixm.models.search_rescue_service_time_slice_type import (
    SearchRescueServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SearchRescueServiceTimeSlice(SearchRescueServiceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
