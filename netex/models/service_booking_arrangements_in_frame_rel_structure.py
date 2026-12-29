from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .service_booking_arrangement import ServiceBookingArrangement

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceBookingArrangementsInFrameRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for containment in frame of SERVICE BOOKING ARRANGEMENTs.

    Attributes:
        service_booking_arrangement: Information on booking rules and
            additional data allowing the user to take the decision to
            book a service and to undertake the booking of a LOCAL
            SERVICE.
    """

    class Meta:
        name = "serviceBookingArrangementsInFrame_RelStructure"

    service_booking_arrangement: Sequence[ServiceBookingArrangement] = field(
        default_factory=list,
        metadata={
            "name": "ServiceBookingArrangement",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
