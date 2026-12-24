from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.route_dmetime_slice import RouteDmetimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteDmetimeSlicePropertyType:
    class Meta:
        name = "RouteDMETimeSlicePropertyType"

    route_dmetime_slice: RouteDmetimeSlice = field(
        metadata={
            "name": "RouteDMETimeSlice",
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
