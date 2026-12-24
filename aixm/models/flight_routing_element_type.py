from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.aerial_refuelling_property_type import (
    AerialRefuellingPropertyType,
)
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.airspace_property_type import AirspacePropertyType
from aixm.models.code_comparison_type import CodeComparisonType
from aixm.models.code_speed_reference_type import CodeSpeedReferenceType
from aixm.models.designated_point_property_type import (
    DesignatedPointPropertyType,
)
from aixm.models.direct_flight_segment_property_type import (
    DirectFlightSegmentPropertyType,
)
from aixm.models.flight_restriction_level_property_type import (
    FlightRestrictionLevelPropertyType,
)
from aixm.models.navaid_property_type import NavaidPropertyType
from aixm.models.no_sequence_type import NoSequenceType
from aixm.models.note_property_type import NotePropertyType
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
from aixm.models.touch_down_lift_off_property_type import (
    TouchDownLiftOffPropertyType,
)
from aixm.models.val_speed_type import ValSpeedType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRoutingElementType(AbstractAixmobjectType):
    order_number: NoSequenceType | None = field(
        default=None,
        metadata={
            "name": "orderNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    speed: ValSpeedType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    speed_reference: CodeSpeedReferenceType | None = field(
        default=None,
        metadata={
            "name": "speedReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    speed_criteria: CodeComparisonType | None = field(
        default=None,
        metadata={
            "name": "speedCriteria",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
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
    choice: (
        DirectFlightSegmentPropertyType
        | RoutePortionPropertyType
        | StandardInstrumentDeparturePropertyType
        | StandardInstrumentArrivalPropertyType
        | DesignatedPointPropertyType
        | NavaidPropertyType
        | PointPropertyType2
        | RunwayCentrelinePointPropertyType
        | TouchDownLiftOffPropertyType
        | FlightRoutingElementType.PointElementAirportReferencePoint
        | AirspacePropertyType
        | FlightRoutingElementType.ElementAirportHeliportElement
        | AerialRefuellingPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "element_directFlightElement",
                    "type": DirectFlightSegmentPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "element_routePortionElement",
                    "type": RoutePortionPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "element_standardInstrumentDepartureElement",
                    "type": StandardInstrumentDeparturePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "element_standardInstrumentArrivalElement",
                    "type": StandardInstrumentArrivalPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointElement_fixDesignatedPoint",
                    "type": DesignatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointElement_navaidSystem",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointElement_position",
                    "type": PointPropertyType2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointElement_runwayPoint",
                    "type": RunwayCentrelinePointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointElement_aimingPoint",
                    "type": TouchDownLiftOffPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointElement_airportReferencePoint",
                    "type": ForwardRef(
                        "FlightRoutingElementType.PointElementAirportReferencePoint"
                    ),
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "element_airspaceElement",
                    "type": AirspacePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "element_airportHeliportElement",
                    "type": ForwardRef(
                        "FlightRoutingElementType.ElementAirportHeliportElement"
                    ),
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "element_aerialRefuellingElement",
                    "type": AerialRefuellingPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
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
    extension: list[FlightRoutingElementType.Extension] = field(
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
    class PointElementAirportReferencePoint(AirportHeliportPropertyType):
        class Meta:
            global_type = False
            nillable = True

    @dataclass(kw_only=True)
    class ElementAirportHeliportElement(AirportHeliportPropertyType):
        class Meta:
            global_type = False
            nillable = True
