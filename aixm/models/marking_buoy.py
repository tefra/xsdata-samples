from __future__ import annotations

from dataclasses import dataclass

from aixm.models.marking_buoy_type import MarkingBuoyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkingBuoy(MarkingBuoyType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
