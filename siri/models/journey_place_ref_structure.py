from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyPlaceRefStructure:
    """
    Reference to a PLACE visited by a VEHICLE JOURNEY.
    """

    value: str = field()
