from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class StopPlaceComponentRefStructure:
    """
    Type for reference to STOP PLACE.
    """

    value: str = field()
