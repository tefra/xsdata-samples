from __future__ import annotations

from dataclasses import dataclass

from aixm.models.guidance_line_marking_type import GuidanceLineMarkingType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLineMarking(GuidanceLineMarkingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
