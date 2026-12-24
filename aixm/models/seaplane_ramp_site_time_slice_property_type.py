from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.seaplane_ramp_site_time_slice import SeaplaneRampSiteTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SeaplaneRampSiteTimeSlicePropertyType:
    seaplane_ramp_site_time_slice: SeaplaneRampSiteTimeSlice = field(
        metadata={
            "name": "SeaplaneRampSiteTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
