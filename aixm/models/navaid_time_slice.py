from __future__ import annotations

from dataclasses import dataclass

from aixm.models.navaid_time_slice_type import NavaidTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidTimeSlice(NavaidTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
