from __future__ import annotations

from dataclasses import dataclass, field

from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .booking_arrangements_structure import BookingArrangementsStructure
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CancellingVersionStructure(UsageParameterVersionStructure):
    """
    Type for CANCELLING.

    Attributes:
        booking_arrangements_or_booking_arrangements:
        cancellation_allowed: Whether Cancellation is allowed. +v1.2.2
        booking_deposit_refundable: Whether a booking deposit is
            refunded on cancellation. +v1.2.2
    """

    class Meta:
        name = "Cancelling_VersionStructure"

    booking_arrangements_or_booking_arrangements: (
        BookingArrangementsRelStructure | BookingArrangementsStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bookingArrangements",
                    "type": BookingArrangementsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingArrangements",
                    "type": BookingArrangementsStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    cancellation_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "CancellationAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    booking_deposit_refundable: bool | None = field(
        default=None,
        metadata={
            "name": "BookingDepositRefundable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
