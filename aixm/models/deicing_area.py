from __future__ import annotations

from dataclasses import dataclass

from aixm.models.deicing_area_type import DeicingAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DeicingArea(DeicingAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
