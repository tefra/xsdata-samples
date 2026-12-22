from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.modified_point_in_journey_pattern import (
    ModifiedPointInJourneyPattern,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ChangedPoints:
    changed_point: list[ModifiedPointInJourneyPattern] = field(
        default_factory=list,
        metadata={
            "name": "ChangedPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
