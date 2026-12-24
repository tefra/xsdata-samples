from __future__ import annotations

from dataclasses import dataclass

from aixm.models.guidance_line_type import GuidanceLineType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLine(GuidanceLineType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
