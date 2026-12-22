from __future__ import annotations

from dataclasses import dataclass

from siri.models.journey_pattern_ref_structure import (
    JourneyPatternRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyPatternRef(JourneyPatternRefStructure):
    """
    Reference to a JOURNEY PATTERN.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
