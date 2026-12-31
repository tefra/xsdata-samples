from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.related_journey_part_structure import (
    RelatedJourneyPartStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyRelationInfoGroupJourneyParts:
    """
    :ivar journey_part_info: Information about related parts of JOURNEY.
        (since SIRI 2.1)
    """

    class Meta:
        global_type = False

    journey_part_info: list[RelatedJourneyPartStructure] = field(
        default_factory=list,
        metadata={
            "name": "JourneyPartInfo",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
