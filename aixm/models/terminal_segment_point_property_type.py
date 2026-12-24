from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.terminal_segment_point import TerminalSegmentPoint

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TerminalSegmentPointPropertyType(AbstractAixmpropertyType):
    terminal_segment_point: TerminalSegmentPoint | None = field(
        metadata={
            "name": "TerminalSegmentPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
