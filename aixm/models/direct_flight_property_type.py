from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.direct_flight_class import DirectFlightClass
from aixm.models.direct_flight_segment import DirectFlightSegment

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DirectFlightPropertyType(AbstractAixmpropertyType):
    direct_flight_segment_or_direct_flight_class: (
        DirectFlightSegment | DirectFlightClass | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DirectFlightSegment",
                    "type": DirectFlightSegment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DirectFlightClass",
                    "type": DirectFlightClass,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
            ),
        },
    )
