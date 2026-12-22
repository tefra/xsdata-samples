from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DestinationRefStructure:
    """
    Type for reference to a DESTINATION.
    """

    value: str = field()
