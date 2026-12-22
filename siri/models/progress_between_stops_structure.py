from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProgressBetweenStopsStructure:
    """
    Type for Progress between stops.

    :ivar link_distance: The total distance in metres between the
        previous stop and the next stop.
    :ivar percentage: Percentage along link that VEHICLE has travelled.
    """

    link_distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "LinkDistance",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "Percentage",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
