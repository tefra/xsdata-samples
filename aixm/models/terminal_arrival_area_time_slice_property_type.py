from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.terminal_arrival_area_time_slice import (
    TerminalArrivalAreaTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TerminalArrivalAreaTimeSlicePropertyType:
    terminal_arrival_area_time_slice: TerminalArrivalAreaTimeSlice = field(
        metadata={
            "name": "TerminalArrivalAreaTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
