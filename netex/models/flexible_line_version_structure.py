from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDuration, XmlTime

from .booking_access_enumeration import BookingAccessEnumeration
from .booking_method_enumeration import BookingMethodEnumeration
from .contact_structure import ContactStructure
from .flexible_line_type_enumeration import FlexibleLineTypeEnumeration
from .info_link_structure import InfoLinkStructure
from .line_version_structure import LineVersionStructure
from .multilingual_string import MultilingualString
from .purchase_moment_enumeration import PurchaseMomentEnumeration
from .purchase_when_enumeration import PurchaseWhenEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleLineVersionStructure(LineVersionStructure):
    """
    Type for FLEXIBLE LINE.

    Attributes:
        flexible_line_type: Type of FLEXIBLE LINE is DEPRECATED: please
            use Type of LINE. -v2.0
        choice:
    """

    class Meta:
        name = "FlexibleLine_VersionStructure"

    flexible_line_type: FlexibleLineTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FlexibleLineType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice: Sequence[
        ContactStructure
        | FlexibleLineVersionStructure.BookingMethods
        | BookingAccessEnumeration
        | PurchaseWhenEnumeration
        | FlexibleLineVersionStructure.BuyWhen
        | XmlTime
        | FlexibleLineVersionStructure.MinimumBookingPeriod
        | FlexibleLineVersionStructure.MaximumBookingPeriod
        | InfoLinkStructure
        | MultilingualString
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BookingContact",
                    "type": ContactStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingMethods",
                    "type": ForwardRef(
                        "FlexibleLineVersionStructure.BookingMethods"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingAccess",
                    "type": BookingAccessEnumeration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookWhen",
                    "type": PurchaseWhenEnumeration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BuyWhen",
                    "type": ForwardRef("FlexibleLineVersionStructure.BuyWhen"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LatestBookingTime",
                    "type": XmlTime,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "MinimumBookingPeriod",
                    "type": ForwardRef(
                        "FlexibleLineVersionStructure.MinimumBookingPeriod"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "MaximumBookingPeriod",
                    "type": ForwardRef(
                        "FlexibleLineVersionStructure.MaximumBookingPeriod"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingUrl",
                    "type": InfoLinkStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingNote",
                    "type": MultilingualString,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "max_occurs": 10,
        },
    )

    @dataclass(kw_only=True)
    class BookingMethods:
        value: Sequence[BookingMethodEnumeration] = field(
            default_factory=list,
            metadata={
                "tokens": True,
            },
        )

    @dataclass(kw_only=True)
    class BuyWhen:
        value: Sequence[PurchaseMomentEnumeration] = field(
            default_factory=list,
            metadata={
                "tokens": True,
            },
        )

    @dataclass(kw_only=True)
    class MinimumBookingPeriod:
        value: XmlDuration = field()

    @dataclass(kw_only=True)
    class MaximumBookingPeriod:
        value: XmlDuration = field()
