from __future__ import annotations

from dataclasses import dataclass

from aixm.models.seaplane_ramp_site_time_slice_type import (
    SeaplaneRampSiteTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SeaplaneRampSiteTimeSlice(SeaplaneRampSiteTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
