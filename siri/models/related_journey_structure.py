from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connecting_journey_ref_structure import (
    ConnectingJourneyRefStructure,
)
from siri.models.journey_relation_info_group_journey_parts import (
    JourneyRelationInfoGroupJourneyParts,
)
from siri.models.related_call_structure import RelatedCallStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RelatedJourneyStructure(ConnectingJourneyRefStructure):
    call_info_or_journey_parts: (
        RelatedCallStructure | JourneyRelationInfoGroupJourneyParts | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CallInfo",
                    "type": RelatedCallStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "JourneyParts",
                    "type": JourneyRelationInfoGroupJourneyParts,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
