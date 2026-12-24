from __future__ import annotations

from dataclasses import dataclass

from aixm.models.terminal_segment_point_type import TerminalSegmentPointType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TerminalSegmentPoint(TerminalSegmentPointType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
