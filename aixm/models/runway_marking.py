from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_marking_type import RunwayMarkingType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayMarking(RunwayMarkingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
