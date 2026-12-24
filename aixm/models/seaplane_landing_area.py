from __future__ import annotations

from dataclasses import dataclass

from aixm.models.seaplane_landing_area_type import SeaplaneLandingAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SeaplaneLandingArea(SeaplaneLandingAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
