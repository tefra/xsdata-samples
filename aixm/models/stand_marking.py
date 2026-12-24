from __future__ import annotations

from dataclasses import dataclass

from aixm.models.stand_marking_type import StandMarkingType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandMarking(StandMarkingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
