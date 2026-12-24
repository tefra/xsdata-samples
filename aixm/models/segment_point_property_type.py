from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.aerial_refuelling_point import AerialRefuellingPoint
from aixm.models.en_route_segment_point import EnRouteSegmentPoint
from aixm.models.terminal_segment_point import TerminalSegmentPoint

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SegmentPointPropertyType(AbstractAixmpropertyType):
    terminal_segment_point_or_en_route_segment_point_or_aerial_refuelling_point: (
        TerminalSegmentPoint
        | EnRouteSegmentPoint
        | AerialRefuellingPoint
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TerminalSegmentPoint",
                    "type": TerminalSegmentPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "EnRouteSegmentPoint",
                    "type": EnRouteSegmentPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AerialRefuellingPoint",
                    "type": AerialRefuellingPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
            ),
        },
    )
