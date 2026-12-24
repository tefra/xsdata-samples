from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_distance_indication_type import (
    CodeDistanceIndicationType,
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
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DistanceIndicationTimeSliceType(AbstractAixmtimeSliceType):
    distance: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_reception_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumReceptionAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeDistanceIndicationType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    fix: DesignatedPointPropertyType | None = field(
        default=None,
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
                    "name": "pointChoice_fixDesignatedPoint",
                    "type": DesignatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_navaidSystem",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_position",
                    "type": PointPropertyType2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_runwayPoint",
                    "type": RunwayCentrelinePointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_aimingPoint",
                    "type": TouchDownLiftOffPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_airportReferencePoint",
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
    extension: list[DistanceIndicationTimeSliceType.Extension] = field(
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
