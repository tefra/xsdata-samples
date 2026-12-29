from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .day_type_refs_rel_structure import DayTypeRefsRelStructure
from .entity_in_version_structure import (
    DataManagedObjectStructure,
    DayTypesRelStructure,
)
from .fare_class_enumeration import FareClassEnumeration
from .group_reservation_structure import GroupReservationStructure
from .multilingual_string import MultilingualString
from .occupancy_enumeration import OccupancyEnumeration
from .powered_train_ref import PoweredTrainRef
from .tractive_element_type_ref import TractiveElementTypeRef
from .trailing_element_type_ref import TrailingElementTypeRef
from .train_component_coupling_structure import TrainComponentCouplingStructure
from .train_element import TrainElement
from .train_element_ref import TrainElementRef
from .train_ref import TrainRef
from .unpowered_train_ref import UnpoweredTrainRef
from .vehicle_orientation_enumeration import VehicleOrientationEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OccupancyViewVersionStructure(DataManagedObjectStructure):
    """
    Type for an Occupancy.

    Attributes:
        day_type_refs: DAY TYPEs for BLOCK.
        day_types: Reusable DAY TYPE in SERVICE CALENDAR FRAME.
        label: Label for TRAIN COMPONENT.
        description: Description of TRAIN COMPONENT.
        train_ref:
        choice:
        operational_orientation: Orientation of the TRAIN ELEMENT within
            the TRAIN. +v1.1.
        forward_coupling: The nature of the coupling between the TRAIN
            COMPONENT and the TRAIN COMPONENT ahead of it within the
            TRAIN. +v2.0
        fare_class: Fare class in VEHICLE for which occupancy or
            capacities are specified.
        passenger_category: Adult, child, wheelchair etc.
        occupancy_level: An approximate figure of how occupied or full a
            VEHICLE and its parts are, e.g. 'manySeatsAvailable' or
            'standingRoomOnly'. More accurate data can be provided by
            the individual occupancies or capacities below.
        occupancy_percentage: Utilised percentage of maximum payload
            after departing the STOP POINT. 100 means that no further
            passengers can be added.
        alighting_count: Total number of alighting passengers for this
            vehicle journey at this STOP POINT.
        boarding_count: Total number of boarding passengers for this
            vehicle journey at this STOP POINT.
        onboard_count: Total number of passengers on-board after
            departing the STOP POINT.
        special_places_occupied: Total number of special places, e.g.
            seats for the disabled or lounge seats, that are occupied
            after departing the STOP POINT.
        pushchairs_onboard_count: Total number of pushchairs on-board
            after departing the STOP POINT.
        wheelchairs_onboard_count: Total number of wheelchairs on-board
            after departing the STOP POINT.
        prams_onboard_count: Total number of prams on-board after
            departing the STOP POINT.
        bicycle_onboard_count: Total number of bicycles on-board, i.e.,
            number of bicycle racks that are occupied after departing
            the STOP POINT.
        total_number_of_reserved_seats: Total number of booked seats
            from individual and group reservations.
        group_reservation: Reservations of travel groups, i.e., name of
            group and number of seats booked.
    """

    class Meta:
        name = "OccupancyView_VersionStructure"

    day_type_refs: DayTypeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypeRefs",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_types: DayTypesRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
    train_ref: UnpoweredTrainRef | PoweredTrainRef | TrainRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "UnpoweredTrainRef",
                    "type": UnpoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PoweredTrainRef",
                    "type": PoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    choice: (
        TrailingElementTypeRef
        | TractiveElementTypeRef
        | TrainElementRef
        | TrainElement
        | None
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
                {
                    "name": "TrainElementRef",
                    "type": TrainElementRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainElement",
                    "type": TrainElement,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    operational_orientation: VehicleOrientationEnumeration | None = field(
        default=None,
        metadata={
            "name": "OperationalOrientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "forwards",
        },
    )
    forward_coupling: TrainComponentCouplingStructure | None = field(
        default=None,
        metadata={
            "name": "ForwardCoupling",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_class: FareClassEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passenger_category: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "PassengerCategory",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    occupancy_level: OccupancyEnumeration | None = field(
        default=None,
        metadata={
            "name": "OccupancyLevel",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    occupancy_percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "OccupancyPercentage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alighting_count: int | None = field(
        default=None,
        metadata={
            "name": "AlightingCount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_count: int | None = field(
        default=None,
        metadata={
            "name": "BoardingCount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "OnboardCount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    special_places_occupied: int | None = field(
        default=None,
        metadata={
            "name": "SpecialPlacesOccupied",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pushchairs_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "PushchairsOnboardCount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchairs_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "WheelchairsOnboardCount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prams_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "PramsOnboardCount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bicycle_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "BicycleOnboardCount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    total_number_of_reserved_seats: int | None = field(
        default=None,
        metadata={
            "name": "TotalNumberOfReservedSeats",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    group_reservation: Sequence[GroupReservationStructure] = field(
        default_factory=list,
        metadata={
            "name": "GroupReservation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
