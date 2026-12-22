from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyPatternRefStructure:
    """
    Type for reference to a JOURNEY PATTERN.
    """

    value: str = field()
