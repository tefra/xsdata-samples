from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDuration, XmlTime

from .booking_access_enumeration import BookingAccessEnumeration
from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .booking_method_enumeration import BookingMethodEnumeration
from .contact_structure import ContactStructure
from .dated_special_service_ref import DatedSpecialServiceRef
from .dated_vehicle_journey_ref import DatedVehicleJourneyRef
from .dead_run_ref import DeadRunRef
from .entity_in_version_structure import DataManagedObjectStructure
from .flexible_service_enumeration import FlexibleServiceEnumeration
from .info_link_structure import InfoLinkStructure
from .multilingual_string import MultilingualString
from .normal_dated_vehicle_journey_ref import NormalDatedVehicleJourneyRef
from .purchase_moment_enumeration import PurchaseMomentEnumeration
from .purchase_when_enumeration import PurchaseWhenEnumeration
from .service_journey_ref import ServiceJourneyRef
from .single_journey_ref import SingleJourneyRef
from .special_service_ref import SpecialServiceRef
from .template_service_journey_ref import TemplateServiceJourneyRef
from .type_of_flexible_service_ref import TypeOfFlexibleServiceRef
from .vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleServicePropertiesVersionStructure(DataManagedObjectStructure):
    """
    Type for FLEXIBLE SERVICE PROPERTies.

    Attributes:
        choice:
        type_of_flexible_service_ref:
        flexible_service_type: Flexible service type is
            FixedPassingTimes/DynamicPassingTimes/FixedHeadwayFrequency
            (in the last value, this provides a maximum waiting time,
            but no passing time is defined, all is done dynamically
            depending on the demand). A NotFlexible value is probably
            also required to clearly state that a Stop (i.e. Point in
            JP) is not flexible when others are.
        cancellation_possible: Whether cancellation is always possible
            (meaning the Operator can decided to cancel, usually because
            there are not enough people, or they are too busy to run
            service).
        change_of_time_possible: Whether the time of the service may be
            altered.
        choice_1:
    """

    class Meta:
        name = "FlexibleServiceProperties_VersionStructure"

    choice: (
        SingleJourneyRef
        | NormalDatedVehicleJourneyRef
        | DatedVehicleJourneyRef
        | DatedSpecialServiceRef
        | SpecialServiceRef
        | TemplateServiceJourneyRef
        | ServiceJourneyRef
        | DeadRunRef
        | VehicleJourneyRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SingleJourneyRef",
                    "type": SingleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "NormalDatedVehicleJourneyRef",
                    "type": NormalDatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": DatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DatedSpecialServiceRef",
                    "type": DatedSpecialServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SpecialServiceRef",
                    "type": SpecialServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TemplateServiceJourneyRef",
                    "type": TemplateServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceJourneyRef",
                    "type": ServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeadRunRef",
                    "type": DeadRunRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    type_of_flexible_service_ref: TypeOfFlexibleServiceRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfFlexibleServiceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flexible_service_type: FlexibleServiceEnumeration | None = field(
        default=None,
        metadata={
            "name": "FlexibleServiceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    cancellation_possible: bool | None = field(
        default=None,
        metadata={
            "name": "CancellationPossible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    change_of_time_possible: bool | None = field(
        default=None,
        metadata={
            "name": "ChangeOfTimePossible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice_1: Sequence[
        BookingArrangementsRelStructure
        | ContactStructure
        | FlexibleServicePropertiesVersionStructure.BookingMethods
        | BookingAccessEnumeration
        | PurchaseWhenEnumeration
        | FlexibleServicePropertiesVersionStructure.BuyWhen
        | XmlTime
        | FlexibleServicePropertiesVersionStructure.MinimumBookingPeriod
        | FlexibleServicePropertiesVersionStructure.MaximumBookingPeriod
        | InfoLinkStructure
        | MultilingualString
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bookingArrangements",
                    "type": BookingArrangementsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingContact",
                    "type": ContactStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingMethods",
                    "type": ForwardRef(
                        "FlexibleServicePropertiesVersionStructure.BookingMethods"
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
                    "type": ForwardRef(
                        "FlexibleServicePropertiesVersionStructure.BuyWhen"
                    ),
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
                        "FlexibleServicePropertiesVersionStructure.MinimumBookingPeriod"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "MaximumBookingPeriod",
                    "type": ForwardRef(
                        "FlexibleServicePropertiesVersionStructure.MaximumBookingPeriod"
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
    class MaximumBookingPeriod:
        value: XmlDuration = field()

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
