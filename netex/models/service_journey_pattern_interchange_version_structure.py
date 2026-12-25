from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from .interchange_version_structure import InterchangeVersionStructure
from .journey_pattern_ref_structure import JourneyPatternRefStructure
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .service_journey_pattern_ref_structure import (
    ServiceJourneyPatternRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyPatternInterchangeVersionStructure(
    InterchangeVersionStructure
):
    class Meta:
        name = "ServiceJourneyPatternInterchange_VersionStructure"

    from_point_ref: ScheduledStopPointRefStructure = field(
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    from_visit_number: int | None = field(
        default=None,
        metadata={
            "name": "FromVisitNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "1",
        },
    )
    to_point_ref: ScheduledStopPointRefStructure = field(
        metadata={
            "name": "ToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_visit_number: int | None = field(
        default=None,
        metadata={
            "name": "ToVisitNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "1",
        },
    )
    choice: Sequence[
        ServiceJourneyPatternInterchangeVersionStructure.FromJourneyPatternRef
        | ServiceJourneyPatternInterchangeVersionStructure.ToJourneyPatternRef
        | ServiceJourneyPatternInterchangeVersionStructure.FromServiceJourneyPatternRef
        | ServiceJourneyPatternInterchangeVersionStructure.ToServiceJourneyPatternRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FromJourneyPatternRef",
                    "type": ForwardRef(
                        "ServiceJourneyPatternInterchangeVersionStructure.FromJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToJourneyPatternRef",
                    "type": ForwardRef(
                        "ServiceJourneyPatternInterchangeVersionStructure.ToJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FromServiceJourneyPatternRef",
                    "type": ForwardRef(
                        "ServiceJourneyPatternInterchangeVersionStructure.FromServiceJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToServiceJourneyPatternRef",
                    "type": ForwardRef(
                        "ServiceJourneyPatternInterchangeVersionStructure.ToServiceJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class FromJourneyPatternRef(JourneyPatternRefStructure):
        pass

    @dataclass(kw_only=True)
    class ToJourneyPatternRef(JourneyPatternRefStructure):
        pass

    @dataclass(kw_only=True)
    class FromServiceJourneyPatternRef(ServiceJourneyPatternRefStructure):
        pass

    @dataclass(kw_only=True)
    class ToServiceJourneyPatternRef(ServiceJourneyPatternRefStructure):
        pass
