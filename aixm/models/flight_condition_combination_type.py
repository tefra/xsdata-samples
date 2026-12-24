from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.abstract_properties_with_schedule_type import (
    AbstractPropertiesWithScheduleType,
)
from aixm.models.aerial_refuelling_property_type import (
    AerialRefuellingPropertyType,
)
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.airspace_border_crossing_property_type import (
    AirspaceBorderCrossingPropertyType,
)
from aixm.models.airspace_property_type import AirspacePropertyType
from aixm.models.code_flow_condition_operation_type import (
    CodeFlowConditionOperationType,
)
from aixm.models.designated_point_property_type import (
    DesignatedPointPropertyType,
)
from aixm.models.direct_flight_property_type import DirectFlightPropertyType
from aixm.models.flight_characteristic_property_type import (
    FlightCharacteristicPropertyType,
)
from aixm.models.flight_condition_circumstance_property_type import (
    FlightConditionCircumstancePropertyType,
)
from aixm.models.flight_restriction_level_property_type import (
    FlightRestrictionLevelPropertyType,
)
from aixm.models.meteorology_property_type import MeteorologyPropertyType
from aixm.models.navaid_property_type import NavaidPropertyType
from aixm.models.no_sequence_type import NoSequenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)
from aixm.models.point_property_type_2 import PointPropertyType2
from aixm.models.route_portion_property_type import RoutePortionPropertyType
from aixm.models.runway_centreline_point_property_type import (
    RunwayCentrelinePointPropertyType,
)
from aixm.models.standard_instrument_arrival_property_type import (
    StandardInstrumentArrivalPropertyType,
)
from aixm.models.standard_instrument_departure_property_type import (
    StandardInstrumentDeparturePropertyType,
)
from aixm.models.timesheet_property_type import TimesheetPropertyType
from aixm.models.touch_down_lift_off_property_type import (
    TouchDownLiftOffPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightConditionCombinationType(AbstractPropertiesWithScheduleType):
    time_interval: list[TimesheetPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "timeInterval",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    special_date_authority: list[OrganisationAuthorityPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "specialDateAuthority",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    logical_operator: CodeFlowConditionOperationType | None = field(
        default=None,
        metadata={
            "name": "logicalOperator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    element: list[FlightConditionElementPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[FlightConditionCombinationType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class FlightConditionCombination(FlightConditionCombinationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightConditionCombinationPropertyType(AbstractAixmpropertyType):
    flight_condition_combination: FlightConditionCombination | None = field(
        metadata={
            "name": "FlightConditionCombination",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )


@dataclass(kw_only=True)
class FlightConditionElementType(AbstractAixmobjectType):
    index: NoSequenceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    choice: (
        MeteorologyPropertyType
        | AircraftCharacteristicPropertyType
        | FlightCharacteristicPropertyType
        | DirectFlightPropertyType
        | AirspaceBorderCrossingPropertyType
        | FlightConditionCombinationPropertyType
        | RoutePortionPropertyType
        | StandardInstrumentDeparturePropertyType
        | StandardInstrumentArrivalPropertyType
        | OrganisationAuthorityPropertyType
        | DesignatedPointPropertyType
        | NavaidPropertyType
        | PointPropertyType2
        | RunwayCentrelinePointPropertyType
        | TouchDownLiftOffPropertyType
        | FlightConditionElementType.SignificantPointConditionAirportReferencePoint
        | AirspacePropertyType
        | FlightConditionElementType.FlightConditionAirportHeliportCondition
        | AerialRefuellingPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "flightCondition_weather",
                    "type": MeteorologyPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_aircraft",
                    "type": AircraftCharacteristicPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_flight",
                    "type": FlightCharacteristicPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_directFlightCondition",
                    "type": DirectFlightPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_borderCrossingCondition",
                    "type": AirspaceBorderCrossingPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_operand",
                    "type": FlightConditionCombinationPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_routePortionCondition",
                    "type": RoutePortionPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_standardInstrumentDepartureCondition",
                    "type": StandardInstrumentDeparturePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_standardInstrumentArrivalCondition",
                    "type": StandardInstrumentArrivalPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_organisationCondition",
                    "type": OrganisationAuthorityPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "significantPointCondition_fixDesignatedPoint",
                    "type": DesignatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "significantPointCondition_navaidSystem",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "significantPointCondition_position",
                    "type": PointPropertyType2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "significantPointCondition_runwayPoint",
                    "type": RunwayCentrelinePointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "significantPointCondition_aimingPoint",
                    "type": TouchDownLiftOffPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "significantPointCondition_airportReferencePoint",
                    "type": ForwardRef(
                        "FlightConditionElementType.SignificantPointConditionAirportReferencePoint"
                    ),
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "flightCondition_airspaceCondition",
                    "type": AirspacePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "flightCondition_airportHeliportCondition",
                    "type": ForwardRef(
                        "FlightConditionElementType.FlightConditionAirportHeliportCondition"
                    ),
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "flightCondition_aerialRefuellingCondition",
                    "type": AerialRefuellingPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    operational_condition: FlightConditionCircumstancePropertyType | None = (
        field(
            default=None,
            metadata={
                "name": "operationalCondition",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    flight_level: list[FlightRestrictionLevelPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "flightLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[FlightConditionElementType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class FlightConditionAirportHeliportCondition(AirportHeliportPropertyType):
        class Meta:
            global_type = False
            nillable = True

    @dataclass(kw_only=True)
    class SignificantPointConditionAirportReferencePoint(
        AirportHeliportPropertyType
    ):
        class Meta:
            global_type = False
            nillable = True


@dataclass(kw_only=True)
class FlightConditionElement(FlightConditionElementType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightConditionElementPropertyType(AbstractAixmpropertyType):
    flight_condition_element: FlightConditionElement | None = field(
        metadata={
            "name": "FlightConditionElement",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
