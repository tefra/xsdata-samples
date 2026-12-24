from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.floating_dock_site_time_slice import FloatingDockSiteTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FloatingDockSiteTimeSlicePropertyType:
    floating_dock_site_time_slice: FloatingDockSiteTimeSlice = field(
        metadata={
            "name": "FloatingDockSiteTimeSlice",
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
