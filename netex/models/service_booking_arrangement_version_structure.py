from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .booking_arrangement_version_structure import (
    BookingArrangementVersionStructure,
)
from .booking_charge_type_enumeration import BookingChargeTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceBookingArrangementVersionStructure(
    BookingArrangementVersionStructure
):
    """
    Version of a SERVICE BOOKING ARRANGEMENT.

    Attributes:
        minimum_booking_duration: Minimum period for which a booking can
            be made. +v.1.2.2
        maximum_booking_duration: Maximum period for which a booking can
            be made. +v.1.2.2
        deposit_required: Whether a deposit is required. +v1.2.2
        booking_charge_type: Nature of booking fee. v1.2.2
    """

    class Meta:
        name = "ServiceBookingArrangement_VersionStructure"

    minimum_booking_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumBookingDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_booking_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumBookingDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deposit_required: bool | None = field(
        default=None,
        metadata={
            "name": "DepositRequired",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_charge_type: BookingChargeTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "BookingChargeType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
