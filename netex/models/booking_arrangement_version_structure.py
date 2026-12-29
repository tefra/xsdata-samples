from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .booking_access_enumeration import BookingAccessEnumeration
from .booking_method_enumeration import BookingMethodEnumeration
from .contact_structure import ContactStructure
from .entity_in_version_structure import DataManagedObjectStructure
from .info_link_structure import InfoLinkStructure
from .multilingual_string import MultilingualString
from .purchase_moment_enumeration import PurchaseMomentEnumeration
from .purchase_when_enumeration import PurchaseWhenEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingArrangementVersionStructure(DataManagedObjectStructure):
    """
    Type for a BOOKING ARRANGEMENT.

    Attributes:
        booking_contact: Contact for Booking. +v1.1
        booking_methods: Allowed Ways of Making a BOOKING.
        booking_access: Who can make a booking. Default is public.
        book_when: When Booking can be made. +V1.1
        buy_when: When purchase can be made. +V1.1
        latest_booking_time: Latest time in day that booking can be
            made.
        minimum_booking_period: Minimum interval in advance of departure
            day or time that Service may be ordered.
        maximum_booking_period: Maximum interval in advance of departure
            day or time that Service may be ordered. +V1.2.2
        booking_url: URL for booking. +V1.1
        booking_note: Note about booking the FLEXIBLE LINE.
    """

    class Meta:
        name = "BookingArrangement_VersionStructure"

    booking_contact: ContactStructure | None = field(
        default=None,
        metadata={
            "name": "BookingContact",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_methods: Sequence[BookingMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "BookingMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    booking_access: BookingAccessEnumeration | None = field(
        default=None,
        metadata={
            "name": "BookingAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    book_when: PurchaseWhenEnumeration | None = field(
        default=None,
        metadata={
            "name": "BookWhen",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    buy_when: Sequence[PurchaseMomentEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "BuyWhen",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    latest_booking_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "LatestBookingTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_booking_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumBookingPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_booking_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumBookingPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_url: InfoLinkStructure | None = field(
        default=None,
        metadata={
            "name": "BookingUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_note: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "BookingNote",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
