from __future__ import annotations

from dataclasses import dataclass

from aixm.models.circling_area_type import CirclingAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CirclingArea(CirclingAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
