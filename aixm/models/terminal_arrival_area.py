from __future__ import annotations

from dataclasses import dataclass

from aixm.models.terminal_arrival_area_type import TerminalArrivalAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TerminalArrivalArea(TerminalArrivalAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
