from __future__ import annotations

from dataclasses import dataclass

from aixm.models.touch_down_lift_off_marking_type import (
    TouchDownLiftOffMarkingType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffMarking(TouchDownLiftOffMarkingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
