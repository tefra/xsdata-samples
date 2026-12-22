from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.arrival_boarding_activity_enumeration import (
    ArrivalBoardingActivityEnumeration,
)
from siri.models.departure_boarding_activity_enumeration import (
    DepartureBoardingActivityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class BoardingStructure:
    """
    Type for boarding restrictions.

    :ivar arrival_boarding_activity: Type of alighting allowed at stop.
        Default is 'Alighting'.
    :ivar departure_boarding_activity: Type of boarding allowed at stop.
        Default is 'Boarding'.
    """

    arrival_boarding_activity: ArrivalBoardingActivityEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "ArrivalBoardingActivity",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "alighting",
            },
        )
    )
    departure_boarding_activity: (
        DepartureBoardingActivityEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "DepartureBoardingActivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "boarding",
        },
    )
