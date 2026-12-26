from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from siri.models.journey_relation_type_enumeration import (
    JourneyRelationTypeEnumeration,
)
from siri.models.related_call_structure import RelatedCallStructure
from siri.models.related_journey import RelatedJourney
from siri.models.related_journey_part_structure import (
    RelatedJourneyPartStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyRelationStructure:
    """
    :ivar journey_relation_type: Specifies the type of the relation,
        e.g., joining, splitting, replacement etc. (since SIRI 2.1)
    :ivar call_info_or_journey_parts:
    :ivar related_journey:
    """

    journey_relation_type: JourneyRelationTypeEnumeration = field(
        metadata={
            "name": "JourneyRelationType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    call_info_or_journey_parts: (
        RelatedCallStructure | JourneyRelationStructure.JourneyParts
    ) = field(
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
                    "type": ForwardRef(
                        "JourneyRelationStructure.JourneyParts"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
    related_journey: list[RelatedJourney] = field(
        default_factory=list,
        metadata={
            "name": "RelatedJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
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
