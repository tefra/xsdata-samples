from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.arrival_boarding_activity_enumeration import (
    ArrivalBoardingActivityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ArrivalBoardingActivity:
    """
    Type of alighting allowed at stop.

    Default is 'Alighting'.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: ArrivalBoardingActivityEnumeration = field(
        default=ArrivalBoardingActivityEnumeration.ALIGHTING
    )
