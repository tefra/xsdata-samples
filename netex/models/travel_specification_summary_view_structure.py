from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from .authority_ref import AuthorityRef
from .car_pooling_service_ref import CarPoolingServiceRef
from .chauffeured_vehicle_service_ref import ChauffeuredVehicleServiceRef
from .class_of_use_ref import ClassOfUseRef
from .companion_profile_ref import CompanionProfileRef
from .condition_summary import ConditionSummary
from .deck_ref import DeckRef
from .equipments_rel_structure import EquipmentsRelStructure
from .facility_set_ref import FacilitySetRef
from .fare_class import FareClass
from .group_of_operators_ref import GroupOfOperatorsRef
from .group_ticket_ref import GroupTicketRef
from .luggage_spot_ref import LuggageSpotRef
from .multilingual_string import MultilingualString
from .online_service_ref import OnlineServiceRef
from .operator_ref import OperatorRef
from .other_deck_space_ref import OtherDeckSpaceRef
from .passenger_seat_ref import PassengerSeatRef
from .passenger_space_ref import PassengerSpaceRef
from .passenger_spot_ref import PassengerSpotRef
from .passenger_vehicle_spot_ref import PassengerVehicleSpotRef
from .restricted_service_facility_set_ref import (
    RestrictedServiceFacilitySetRef,
)
from .series_constraint_refs_rel_structure import (
    SeriesConstraintRefsRelStructure,
)
from .service_facility_set import ServiceFacilitySet
from .service_facility_set_ref import ServiceFacilitySetRef
from .site_facility_set_ref import SiteFacilitySetRef
from .taxi_service_ref import TaxiServiceRef
from .tractive_element_type_ref import TractiveElementTypeRef
from .trailing_element_type_ref import TrailingElementTypeRef
from .train_component_label_assignment_ref import (
    TrainComponentLabelAssignmentRef,
)
from .train_element_ref import TrainElementRef
from .travel_specification_journey_refs_rel_structure import (
    TravelSpecificationJourneyRefsRelStructure,
)
from .travel_specification_summary_endpoint_structure import (
    TravelSpecificationSummaryEndpointStructure,
)
from .type_of_fare_product_ref import TypeOfFareProductRef
from .type_of_product_category_ref import TypeOfProductCategoryRef
from .user_profile_ref import UserProfileRef
from .vehicle_pooler_profile_ref import VehiclePoolerProfileRef
from .vehicle_rental_service_ref import VehicleRentalServiceRef
from .vehicle_sharing_service_ref import VehicleSharingServiceRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelSpecificationSummaryViewStructure:
    """
    Summary of key aspects of TRAVEL SPECIFICATION. +V1.1.

    This data should all be derivable from the detailed specification.
    v+1.1.

    Attributes:
        origin: Origin of Travel. Note that for a point-to-point TARIFF
            the origin is assigned with a DISTANCE MATRIX ELEMENT.
        destination: Destination of Travel. Note that for a
            point-to-point TARIFF the origin is assigned with a DISTANCE
            MATRIX ELEMENT.
        start: Start time for trip or pass.
        end: End time for trip or pass.
        duration: Duration for trip or pass
        journeys: Specified journeys for trip.
        series_constraints: Routing for trip
        authority_ref_or_operator_ref_or_group_of_operators_ref:
        type_of_product_category_ref:
        type_of_fare_product_ref:
        fare_class:
        class_of_use_ref:
        user_profile_ref:
        group_ticket_ref:
        maximum_number_of_users: Maximum number of users on a GROUP
            TICKET.
        train_element_ref:
        train_element_type_ref:
        train_component_label_assignment_ref:
        deck_ref:
        deck_space_ref:
        locatable_spot_ref:
        label: Label of SPOT
        description: Description of PASSENGER SPOT ALLOCATION.
        service_facility_set_ref_or_facility_set_ref:
        passenger_seat_ref:
        service_facility_set:
        seat_equipments: Equipments associated with Seat
        mobility_service_ref_or_common_vehicle_service_ref_or_vehicle_pooling_service_ref:
        condition_summary:
    """

    origin: TravelSpecificationSummaryEndpointStructure | None = field(
        default=None,
        metadata={
            "name": "Origin",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    destination: TravelSpecificationSummaryEndpointStructure | None = field(
        default=None,
        metadata={
            "name": "Destination",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "Start",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "End",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "Duration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journeys: TravelSpecificationJourneyRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    series_constraints: SeriesConstraintRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "seriesConstraints",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    authority_ref_or_operator_ref_or_group_of_operators_ref: (
        AuthorityRef | OperatorRef | GroupOfOperatorsRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AuthorityRef",
                    "type": AuthorityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GroupOfOperatorsRef",
                    "type": GroupOfOperatorsRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    type_of_product_category_ref: TypeOfProductCategoryRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_fare_product_ref: TypeOfFareProductRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfFareProductRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_class: FareClass | None = field(
        default=None,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    class_of_use_ref: ClassOfUseRef | None = field(
        default=None,
        metadata={
            "name": "ClassOfUseRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    user_profile_ref: (
        VehiclePoolerProfileRef | CompanionProfileRef | UserProfileRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VehiclePoolerProfileRef",
                    "type": VehiclePoolerProfileRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CompanionProfileRef",
                    "type": CompanionProfileRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "UserProfileRef",
                    "type": UserProfileRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    group_ticket_ref: GroupTicketRef | None = field(
        default=None,
        metadata={
            "name": "GroupTicketRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_users: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfUsers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    train_element_ref: TrainElementRef | None = field(
        default=None,
        metadata={
            "name": "TrainElementRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    train_element_type_ref: (
        TrailingElementTypeRef | TractiveElementTypeRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrailingElementTypeRef",
                    "type": TrailingElementTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TractiveElementTypeRef",
                    "type": TractiveElementTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    train_component_label_assignment_ref: (
        TrainComponentLabelAssignmentRef | None
    ) = field(
        default=None,
        metadata={
            "name": "TrainComponentLabelAssignmentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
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
        LuggageSpotRef | PassengerVehicleSpotRef | PassengerSpotRef | None
    ) = field(
        default=None,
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
        },
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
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
    passenger_seat_ref: PassengerSeatRef | None = field(
        default=None,
        metadata={
            "name": "PassengerSeatRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_facility_set: ServiceFacilitySet | None = field(
        default=None,
        metadata={
            "name": "ServiceFacilitySet",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    seat_equipments: EquipmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "seatEquipments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mobility_service_ref_or_common_vehicle_service_ref_or_vehicle_pooling_service_ref: (
        OnlineServiceRef
        | VehicleRentalServiceRef
        | VehicleSharingServiceRef
        | ChauffeuredVehicleServiceRef
        | TaxiServiceRef
        | CarPoolingServiceRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OnlineServiceRef",
                    "type": OnlineServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleRentalServiceRef",
                    "type": VehicleRentalServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleSharingServiceRef",
                    "type": VehicleSharingServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ChauffeuredVehicleServiceRef",
                    "type": ChauffeuredVehicleServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TaxiServiceRef",
                    "type": TaxiServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CarPoolingServiceRef",
                    "type": CarPoolingServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    condition_summary: ConditionSummary | None = field(
        default=None,
        metadata={
            "name": "ConditionSummary",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
