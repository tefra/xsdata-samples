from __future__ import annotations

from dataclasses import dataclass

from aixm.models.route_dmetime_slice_type import RouteDmetimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteDmetimeSlice(RouteDmetimeSliceType):
    class Meta:
        name = "RouteDMETimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
