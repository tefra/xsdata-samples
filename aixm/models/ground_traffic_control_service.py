from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ground_traffic_control_service_type import (
    GroundTrafficControlServiceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GroundTrafficControlService(GroundTrafficControlServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
