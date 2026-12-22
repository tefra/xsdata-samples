from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.direction_enum import DirectionEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RoadFilterStructure:
    """
    Type for Parameters to filter Situation Exchange Service requests,
    based on the SITUATION Road, Logically ANDed with other values.

    :ivar road_number: Identifier or number of the road on which the
        reference POINT is located.
    :ivar direction_bound: The DIRECTION at the reference point in terms
        of general destination DIRECTION. If absent both.
    :ivar reference_point_identifier: Road reference POINT identifier,
        unique on the specified road.
    """

    road_number: str | None = field(
        default=None,
        metadata={
            "name": "roadNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "max_length": 1024,
        },
    )
    direction_bound: DirectionEnum | None = field(
        default=None,
        metadata={
            "name": "directionBound",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    reference_point_identifier: str | None = field(
        default=None,
        metadata={
            "name": "referencePointIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "max_length": 1024,
        },
    )
