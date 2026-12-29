from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .booking_arrangement import BookingArrangement
from .booking_arrangement_ref import BookingArrangementRef
from .containment_aggregation_structure import ContainmentAggregationStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingArrangementsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of BookingArrangements.
    """

    class Meta:
        name = "bookingArrangements_RelStructure"

    booking_arrangement_ref_or_booking_arrangement: Sequence[
        BookingArrangementRef | BookingArrangement
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BookingArrangementRef",
                    "type": BookingArrangementRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingArrangement",
                    "type": BookingArrangement,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
