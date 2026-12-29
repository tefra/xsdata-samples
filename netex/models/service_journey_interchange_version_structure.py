from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from .interchange_version_structure import InterchangeVersionStructure
from .journey_ref_structure import JourneyRefStructure
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .service_journey_pattern_interchange_ref import (
    ServiceJourneyPatternInterchangeRef,
)
from .service_journey_ref_structure import ServiceJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyInterchangeVersionStructure(InterchangeVersionStructure):
    """
    Type for SERVICE JOURNEY INTERCHANGE.

    Attributes:
        from_point_ref: SCHEDULED STOP POINT feeding INTERCHANGE.
        from_visit_number: Visit number to distinguish which visit to
            FROM SCHEDULED STOP POINT this is. Default is one. Only
            needed for circular routes with connections at the same stop
            on different visits.
        to_point_ref: SCHEDULED STOP POINT distributing from
            INTERCHANGE.
        to_visit_number: Visit number to distinguish which visit to TO
            SCHEDULED STOP POINT this is. Default is one. Only needed
            for circular routes with connections at the same stop on
            different visits.
        choice:
        service_journey_pattern_interchange_ref:
    """

    class Meta:
        name = "ServiceJourneyInterchange_VersionStructure"

    from_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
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
    to_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "ToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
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
        ServiceJourneyInterchangeVersionStructure.FromJourneyRef
        | ServiceJourneyInterchangeVersionStructure.ToJourneyRef
        | ServiceJourneyInterchangeVersionStructure.FromServiceJourneyRef
        | ServiceJourneyInterchangeVersionStructure.ToServiceJourneyRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FromJourneyRef",
                    "type": ForwardRef(
                        "ServiceJourneyInterchangeVersionStructure.FromJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToJourneyRef",
                    "type": ForwardRef(
                        "ServiceJourneyInterchangeVersionStructure.ToJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FromServiceJourneyRef",
                    "type": ForwardRef(
                        "ServiceJourneyInterchangeVersionStructure.FromServiceJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToServiceJourneyRef",
                    "type": ForwardRef(
                        "ServiceJourneyInterchangeVersionStructure.ToServiceJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )
    service_journey_pattern_interchange_ref: (
        ServiceJourneyPatternInterchangeRef | None
    ) = field(
        default=None,
        metadata={
            "name": "ServiceJourneyPatternInterchangeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class FromJourneyRef(JourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class ToJourneyRef(JourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class FromServiceJourneyRef(ServiceJourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class ToServiceJourneyRef(ServiceJourneyRefStructure):
        pass
