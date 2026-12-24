from __future__ import annotations

from dataclasses import dataclass

from aixm.models.floating_dock_site_time_slice_type import (
    FloatingDockSiteTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FloatingDockSiteTimeSlice(FloatingDockSiteTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
