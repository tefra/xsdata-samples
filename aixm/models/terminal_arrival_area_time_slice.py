from __future__ import annotations

from dataclasses import dataclass

from aixm.models.terminal_arrival_area_time_slice_type import (
    TerminalArrivalAreaTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TerminalArrivalAreaTimeSlice(TerminalArrivalAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
