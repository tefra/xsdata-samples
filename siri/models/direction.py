from __future__ import annotations

from dataclasses import dataclass

from siri.models.direction_structure import DirectionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class Direction(DirectionStructure):
    """
    Description of a DIRECTION.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
