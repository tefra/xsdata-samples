from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .component_orientation_enumeration import ComponentOrientationEnumeration
from .customer_ref import CustomerRef
from .deck_ref import DeckRef
from .entity_in_version_structure import VersionedChildStructure
from .facility_set_ref import FacilitySetRef
from .luggage_spot_ref import LuggageSpotRef
from .multilingual_string import MultilingualString
from .other_deck_space_ref import OtherDeckSpaceRef
from .passenger_space_ref import PassengerSpaceRef
from .passenger_spot_ref import PassengerSpotRef
from .passenger_vehicle_spot_ref import PassengerVehicleSpotRef
from .restricted_service_facility_set_ref import (
    RestrictedServiceFacilitySetRef,
)
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .seat_allocation_method_enumeration import SeatAllocationMethodEnumeration
from .service_facility_set_ref import ServiceFacilitySetRef
from .site_facility_set_ref import SiteFacilitySetRef
from .spot_availability_status_enumeration import (
    SpotAvailabilityStatusEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotAllocationVersionedChildStructure(VersionedChildStructure):
    """
    Type for PASSENGER SPOT ALLOCATION.

    Attributes:
        last_updated: Time that allocations were last updated.
        deck_ref:
        deck_space_ref:
        locatable_spot_ref:
        label: Label of SPOT
        description: Description of PASSENGER SPOT ALLOCATION.
        service_facility_set_ref_or_facility_set_ref:
        primary_orientation: Notional orientation of seat to travel
            (e.g. forwards facing, backwards facing, etc.); may not
            necessarily hold for all parts of journey. See allowed
            values.
        start_stop_point_ref: Start Stop Point for SPOT ALLOCATION
        end_stop_point_ref: End Stop Point for SPOT ALLOCATION
        customer_ref:
        spot_availability_status: Availability status of spot. Default
            is free
        seat_allocation_method: Method used to allocate seat. Default is
            autoassigned
    """

    class Meta:
        name = "PassengerSpotAllocation_VersionedChildStructure"

    last_updated: XmlDateTime = field(
        metadata={
            "name": "LastUpdated",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    deck_ref: DeckRef | None = field(
        default=None,
        metadata={
            "name": "DeckRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_space_ref: OtherDeckSpaceRef | PassengerSpaceRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OtherDeckSpaceRef",
                    "type": OtherDeckSpaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerSpaceRef",
                    "type": PassengerSpaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    locatable_spot_ref: (
        LuggageSpotRef | PassengerVehicleSpotRef | PassengerSpotRef
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "LuggageSpotRef",
                    "type": LuggageSpotRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerVehicleSpotRef",
                    "type": PassengerVehicleSpotRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerSpotRef",
                    "type": PassengerSpotRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    label: MultilingualString = field(
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_facility_set_ref_or_facility_set_ref: (
        RestrictedServiceFacilitySetRef
        | ServiceFacilitySetRef
        | SiteFacilitySetRef
        | FacilitySetRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RestrictedServiceFacilitySetRef",
                    "type": RestrictedServiceFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceFacilitySetRef",
                    "type": ServiceFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SiteFacilitySetRef",
                    "type": SiteFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FacilitySetRef",
                    "type": FacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    primary_orientation: ComponentOrientationEnumeration | None = field(
        default=None,
        metadata={
            "name": "PrimaryOrientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_stop_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "StartStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_stop_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "EndStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_ref: CustomerRef | None = field(
        default=None,
        metadata={
            "name": "CustomerRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spot_availability_status: SpotAvailabilityStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "SpotAvailabilityStatus",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "free",
        },
    )
    seat_allocation_method: SeatAllocationMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "SeatAllocationMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "autoAssigned",
        },
    )
