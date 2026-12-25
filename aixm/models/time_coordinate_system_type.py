from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_time_primitive_type import TimeInstantPropertyType
from aixm.models.time_interval_length_type import TimeIntervalLengthType
from aixm.models.time_position_type import TimePositionType
from aixm.models.time_reference_system_type import TimeReferenceSystemType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeCoordinateSystemType(TimeReferenceSystemType):
    origin_position_or_origin: TimePositionType | TimeInstantPropertyType = (
        field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "originPosition",
                        "type": TimePositionType,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "origin",
                        "type": TimeInstantPropertyType,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
            }
        )
    )
    interval: TimeIntervalLengthType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
