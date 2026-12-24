from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_direct_flight_type import AbstractDirectFlightType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.designated_point_property_type import (
    DesignatedPointPropertyType,
)
from aixm.models.navaid_property_type import NavaidPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.point_property_type_2 import PointPropertyType2
from aixm.models.runway_centreline_point_property_type import (
    RunwayCentrelinePointPropertyType,
)
from aixm.models.touch_down_lift_off_property_type import (
    TouchDownLiftOffPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DirectFlightSegmentType(AbstractDirectFlightType):
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    choice: (
        DesignatedPointPropertyType
        | NavaidPropertyType
        | PointPropertyType2
        | RunwayCentrelinePointPropertyType
        | TouchDownLiftOffPropertyType
        | AirportHeliportPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "end_fixDesignatedPoint",
                    "type": DesignatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "end_navaidSystem",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "end_position",
                    "type": PointPropertyType2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "end_runwayPoint",
                    "type": RunwayCentrelinePointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "end_aimingPoint",
                    "type": TouchDownLiftOffPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "end_airportReferencePoint",
                    "type": AirportHeliportPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    choice_1: (
        DesignatedPointPropertyType
        | NavaidPropertyType
        | PointPropertyType2
        | RunwayCentrelinePointPropertyType
        | TouchDownLiftOffPropertyType
        | AirportHeliportPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "start_fixDesignatedPoint",
                    "type": DesignatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "start_navaidSystem",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "start_position",
                    "type": PointPropertyType2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "start_runwayPoint",
                    "type": RunwayCentrelinePointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "start_aimingPoint",
                    "type": TouchDownLiftOffPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "start_airportReferencePoint",
                    "type": AirportHeliportPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    extension: list[DirectFlightSegmentType.Extension] = field(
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
