from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DatedVehicleJourneyRefStructure:
    """
    Type for reference to a Dated VEHICLE JOURNEY.
    """

    value: str = field()
