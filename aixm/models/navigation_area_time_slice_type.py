from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_navigation_area_type import CodeNavigationAreaType
from aixm.models.designated_point_property_type import (
    DesignatedPointPropertyType,
)
from aixm.models.navaid_property_type import NavaidPropertyType
from aixm.models.navigation_area_sector_property_type import (
    NavigationAreaSectorPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.point_property_type_2 import PointPropertyType2
from aixm.models.runway_centreline_point_property_type import (
    RunwayCentrelinePointPropertyType,
)
from aixm.models.standard_instrument_departure_property_type import (
    StandardInstrumentDeparturePropertyType,
)
from aixm.models.touch_down_lift_off_property_type import (
    TouchDownLiftOffPropertyType,
)
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaTimeSliceType(AbstractAixmtimeSliceType):
    navigation_area_type: CodeNavigationAreaType | None = field(
        default=None,
        metadata={
            "name": "navigationAreaType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_ceiling: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumCeiling",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_visibility: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "minimumVisibility",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    departure: StandardInstrumentDeparturePropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    sector: list[NavigationAreaSectorPropertyType | None] = field(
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
                    "name": "centrePoint_fixDesignatedPoint",
                    "type": DesignatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "centrePoint_navaidSystem",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "centrePoint_position",
                    "type": PointPropertyType2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "centrePoint_runwayPoint",
                    "type": RunwayCentrelinePointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "centrePoint_aimingPoint",
                    "type": TouchDownLiftOffPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "centrePoint_airportReferencePoint",
                    "type": AirportHeliportPropertyType,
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
    extension: list[NavigationAreaTimeSliceType.Extension] = field(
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
