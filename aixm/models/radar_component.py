from __future__ import annotations

from dataclasses import dataclass

from aixm.models.radar_component_type import RadarComponentType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadarComponent(RadarComponentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
