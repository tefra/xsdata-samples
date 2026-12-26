from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from siri.models.connecting_journey_ref_structure import (
    ConnectingJourneyRefStructure,
)
from siri.models.related_call_structure import RelatedCallStructure
from siri.models.related_journey_part_structure import (
    RelatedJourneyPartStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RelatedJourneyStructure(ConnectingJourneyRefStructure):
    call_info_or_journey_parts: (
        RelatedCallStructure | RelatedJourneyStructure.JourneyParts | None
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
                    "type": ForwardRef("RelatedJourneyStructure.JourneyParts"),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class JourneyParts:
        """
        :ivar journey_part_info: Information about related parts of
            JOURNEY. (since SIRI 2.1)
        """

        journey_part_info: list[RelatedJourneyPartStructure] = field(
            default_factory=list,
            metadata={
                "name": "JourneyPartInfo",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
