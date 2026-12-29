from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .booking_arrangements_structure import BookingArrangementsStructure
from .booking_policy_version_structure import BookingPolicyVersionStructure
from .per_basis_enumeration import PerBasisEnumeration
from .reservation_charge_type_enumeration import (
    ReservationChargeTypeEnumeration,
)
from .reservation_enumeration import ReservationEnumeration
from .seat_allocation_method_enumeration import SeatAllocationMethodEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReservingVersionStructure(BookingPolicyVersionStructure):
    """
    Type for RESERVING.

    Attributes:
        reserving_requirements: Nature of reservation required.
        minimum_number_to_reserve: Minimum number of passengers required
            to be able to make a reservation.
        maximum_number_to_reserve: Minimum number of passengers required
            to be able to make a reservation.
        must_reserve_whole_compartment: Must Reserve a whole
            compartment. Default is 'false'.
        reservation_charge_type: Nature of reservation fee.
        fee_basis: Whether there is a fee for reselling.
        has_free_connecting_reservations: Whether there is an additional
            fee for connecting reservations.
        number_of_free_connecting_reservations: Whether there is an
            additional fee for connecting reservations.
        is_fee_refundable: Whether reservation fees is refundable. +v1.1
        booking_arrangements_or_booking_arrangements:
        seat_allocation_method: Method of Seat allocation that is used.
            +V1.1
        reservation_expiry_period: Period after which reservation
            without payment will expire if not paid for. +v1.1
    """

    class Meta:
        name = "Reserving_VersionStructure"

    reserving_requirements: Sequence[ReservationEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ReservingRequirements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    minimum_number_to_reserve: int | None = field(
        default=None,
        metadata={
            "name": "MinimumNumberToReserve",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_to_reserve: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberToReserve",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    must_reserve_whole_compartment: bool | None = field(
        default=None,
        metadata={
            "name": "MustReserveWholeCompartment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    reservation_charge_type: ReservationChargeTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ReservationChargeType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fee_basis: PerBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "FeeBasis",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_free_connecting_reservations: bool | None = field(
        default=None,
        metadata={
            "name": "HasFreeConnectingReservations",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_free_connecting_reservations: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfFreeConnectingReservations",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_fee_refundable: bool | None = field(
        default=None,
        metadata={
            "name": "IsFeeRefundable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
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
    seat_allocation_method: SeatAllocationMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "SeatAllocationMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    reservation_expiry_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ReservationExpiryPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
