from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .service_journey_interchange import ServiceJourneyInterchange
from .service_journey_interchange_ref import ServiceJourneyInterchangeRef
from .service_journey_interchange_view import ServiceJourneyInterchangeView
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyInterchangesRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of SERVICE JOURNEY INTERCHANGE.
    """

    class Meta:
        name = "serviceJourneyInterchanges_RelStructure"

    service_journey_interchange_ref_or_service_journey_interchange_or_service_journey_interchange_view: Sequence[
        ServiceJourneyInterchangeRef
        | ServiceJourneyInterchange
        | ServiceJourneyInterchangeView
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ServiceJourneyInterchangeRef",
                    "type": ServiceJourneyInterchangeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceJourneyInterchange",
                    "type": ServiceJourneyInterchange,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceJourneyInterchangeView",
                    "type": ServiceJourneyInterchangeView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
