from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.compound_train_ref import CompoundTrainRef
from siri.models.connection_link_ref import ConnectionLinkRef
from siri.models.dated_vehicle_journey_ref import DatedVehicleJourneyRef
from siri.models.entrance_to_vehicle_ref import EntranceToVehicleRef
from siri.models.interchange_ref import InterchangeRef
from siri.models.line_ref import LineRef
from siri.models.location_structure import LocationStructure
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.product_category_ref_structure import (
    ProductCategoryRefStructure,
)
from siri.models.service_feature_ref import ServiceFeatureRef
from siri.models.stop_place_component_ref_structure import (
    StopPlaceComponentRefStructure,
)
from siri.models.stop_place_ref_structure import StopPlaceRefStructure
from siri.models.stop_point_ref import StopPointRef
from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_element_ref import TrainElementRef
from siri.models.train_in_compound_train_ref import TrainInCompoundTrainRef
from siri.models.train_ref import TrainRef
from siri.models.vehicle_feature_ref_structure import (
    VehicleFeatureRefStructure,
)
from siri.models.vehicle_ref import VehicleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityLocationStructure:
    """
    Location of the MONITORED FACILITY.

    :ivar line_ref:
    :ivar stop_point_ref:
    :ivar vehicle_ref:
    :ivar compound_train_ref:
    :ivar train_ref_or_train_in_compound_train_ref:
    :ivar train_element_ref_or_train_component_ref:
    :ivar entrance_to_vehicle_ref:
    :ivar dated_vehicle_journey_ref:
    :ivar connection_link_ref:
    :ivar interchange_ref:
    :ivar stop_place_ref: Reference to a STOP PLACE.
    :ivar stop_place_component_id: System identifier of STOP PLACE
        component. Unique at least within STOP PLACE and concrete
        component type.
    :ivar location: Coordinates of the facility.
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
    """

    line_ref: LineRef | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_ref: VehicleRef | None = field(
        default=None,
        metadata={
            "name": "VehicleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    compound_train_ref: CompoundTrainRef | None = field(
        default=None,
        metadata={
            "name": "CompoundTrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_ref_or_train_in_compound_train_ref: (
        TrainRef | TrainInCompoundTrainRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainInCompoundTrainRef",
                    "type": TrainInCompoundTrainRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    train_element_ref_or_train_component_ref: (
        TrainElementRef | TrainComponentRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainElementRef",
                    "type": TrainElementRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainComponentRef",
                    "type": TrainComponentRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    entrance_to_vehicle_ref: EntranceToVehicleRef | None = field(
        default=None,
        metadata={
            "name": "EntranceToVehicleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    dated_vehicle_journey_ref: DatedVehicleJourneyRef | None = field(
        default=None,
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_link_ref: ConnectionLinkRef | None = field(
        default=None,
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    interchange_ref: InterchangeRef | None = field(
        default=None,
        metadata={
            "name": "InterchangeRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_ref: StopPlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_component_id: StopPlaceComponentRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPlaceComponentId",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    location: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "Location",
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
