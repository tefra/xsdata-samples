from __future__ import annotations

from dataclasses import dataclass

from aixm.models.deicing_area_marking_type import DeicingAreaMarkingType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DeicingAreaMarking(DeicingAreaMarkingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
