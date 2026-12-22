from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.aimed_arrival_time import AimedArrivalTime
from siri.models.aimed_departure_time import AimedDepartureTime
from siri.models.aimed_headway_interval import AimedHeadwayInterval
from siri.models.aimed_latest_passenger_access_time import (
    AimedLatestPassengerAccessTime,
)
from siri.models.arrival_boarding_activity import ArrivalBoardingActivity
from siri.models.arrival_formation_assignment import ArrivalFormationAssignment
from siri.models.arrival_operator_refs import ArrivalOperatorRefs
from siri.models.arrival_platform_name import ArrivalPlatformName
from siri.models.departure_boarding_activity import DepartureBoardingActivity
from siri.models.departure_formation_assignment import (
    DepartureFormationAssignment,
)
from siri.models.departure_operator_refs import DepartureOperatorRefs
from siri.models.departure_platform_name import DeparturePlatformName
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.order import Order
from siri.models.planned_stop_assignment_structure import (
    PlannedStopAssignmentStructure,
)
from siri.models.product_category_ref_structure import (
    ProductCategoryRefStructure,
)
from siri.models.service_feature_ref import ServiceFeatureRef
from siri.models.stop_point_ref_structure import StopPointRefStructure
from siri.models.timing_point import TimingPoint
from siri.models.vehicle_feature_ref_structure import (
    VehicleFeatureRefStructure,
)
from siri.models.visit_number import VisitNumber

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TargetedCallStructure:
    """
    Type for a targeted call.

    :ivar stop_point_ref: Reference to a SCHEDULED STOP POINT. Normally
        this will omitted as will be the same as the monitoring point.
    :ivar visit_number:
    :ivar order:
    :ivar timing_point:
    :ivar operator_ref: OPERATOR of a VEHICLE JOURNEY. Note that the
        operator may change over the course of a journey. This should
        show the operator for the current point in the journey. Use
        Journey Parts tp record all the operators in the whole journeyh.
    :ivar product_category_ref: Product Classification of VEHICLE
        JOURNEY- subdivides a transport mode. e.g. express, local.
    :ivar service_feature_ref: Classification of service into arbitrary
        Service categories, e.g. school bus. Recommended SIRI values
        based on TPEG are given in SIRI documentation and enumerated in
        the siri_facilities package. Corresponds to NeTEX TYPE OF
        SERVICE.
    :ivar vehicle_feature_ref: Features of VEHICLE providing journey.
        Recommended SIRI values based on TPEG are given in SIRI
        documentation and enumerated in the siri_facilities package.
    :ivar aimed_arrival_time:
    :ivar arrival_platform_name:
    :ivar arrival_boarding_activity:
    :ivar arrival_stop_assignment: Assignment of planned arrival at
        scheduled STOP POINT to a physical QUAY (platform). If not
        given, assume same as for departure. (since SIRI 2.0).
    :ivar arrival_formation_assignment:
    :ivar arrival_operator_refs:
    :ivar aimed_departure_time:
    :ivar departure_platform_name:
    :ivar departure_boarding_activity:
    :ivar departure_stop_assignment:
    :ivar departure_formation_assignment:
    :ivar departure_operator_refs:
    :ivar aimed_latest_passenger_access_time:
    :ivar aimed_headway_interval:
    """

    stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    visit_number: VisitNumber = field(
        metadata={
            "name": "VisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    order: Order | None = field(
        default=None,
        metadata={
            "name": "Order",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    timing_point: TimingPoint | None = field(
        default=None,
        metadata={
            "name": "TimingPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    product_category_ref: ProductCategoryRefStructure | None = field(
        default=None,
        metadata={
            "name": "ProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_feature_ref: list[ServiceFeatureRef] = field(
        default_factory=list,
        metadata={
            "name": "ServiceFeatureRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_feature_ref: list[VehicleFeatureRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "VehicleFeatureRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_arrival_time: AimedArrivalTime | None = field(
        default=None,
        metadata={
            "name": "AimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_platform_name: ArrivalPlatformName | None = field(
        default=None,
        metadata={
            "name": "ArrivalPlatformName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_boarding_activity: ArrivalBoardingActivity | None = field(
        default=None,
        metadata={
            "name": "ArrivalBoardingActivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_stop_assignment: list[PlannedStopAssignmentStructure] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalStopAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_formation_assignment: list[ArrivalFormationAssignment] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalFormationAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_operator_refs: list[ArrivalOperatorRefs] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalOperatorRefs",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_departure_time: AimedDepartureTime | None = field(
        default=None,
        metadata={
            "name": "AimedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_platform_name: DeparturePlatformName | None = field(
        default=None,
        metadata={
            "name": "DeparturePlatformName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_boarding_activity: DepartureBoardingActivity | None = field(
        default=None,
        metadata={
            "name": "DepartureBoardingActivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_stop_assignment: list[PlannedStopAssignmentStructure] = field(
        default_factory=list,
        metadata={
            "name": "DepartureStopAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_formation_assignment: list[DepartureFormationAssignment] = field(
        default_factory=list,
        metadata={
            "name": "DepartureFormationAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_operator_refs: list[DepartureOperatorRefs] = field(
        default_factory=list,
        metadata={
            "name": "DepartureOperatorRefs",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_latest_passenger_access_time: (
        AimedLatestPassengerAccessTime | None
    ) = field(
        default=None,
        metadata={
            "name": "AimedLatestPassengerAccessTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_headway_interval: AimedHeadwayInterval | None = field(
        default=None,
        metadata={
            "name": "AimedHeadwayInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
