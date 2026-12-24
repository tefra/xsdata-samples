from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.envelope_type import EnvelopeType
from aixm.models.time_position_type import TimePositionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class EnvelopeWithTimePeriodType(EnvelopeType):
    begin_position: TimePositionType = field(
        metadata={
            "name": "beginPosition",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    end_position: TimePositionType = field(
        metadata={
            "name": "endPosition",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    frame: str = field(
        default="#ISO-8601",
        metadata={
            "type": "Attribute",
        },
    )
