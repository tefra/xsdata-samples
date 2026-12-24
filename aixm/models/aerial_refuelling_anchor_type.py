from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.aerial_refuelling_point_property_type import (
    AerialRefuellingPointPropertyType,
)
from aixm.models.airspace_layer_property_type import AirspaceLayerPropertyType
from aixm.models.code_course_type import CodeCourseType
from aixm.models.code_direction_turn_type import CodeDirectionTurnType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.surface_property_type_2 import SurfacePropertyType2
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_speed_type import ValSpeedType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingAnchorType(AbstractAixmobjectType):
    outbound_course: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "outboundCourse",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    outbound_course_type: CodeCourseType | None = field(
        default=None,
        metadata={
            "name": "outboundCourseType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    inbound_course: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "inboundCourse",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    turn_direction: CodeDirectionTurnType | None = field(
        default=None,
        metadata={
            "name": "turnDirection",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    speed_limit: ValSpeedType | None = field(
        default=None,
        metadata={
            "name": "speedLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    leg_separation: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "legSeparation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    leg_length: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "legLength",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    refuelling_base_level: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "refuellingBaseLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    refuelling_base_level_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "refuellingBaseLevelReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent: SurfacePropertyType2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_extent: list[AirspaceLayerPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "verticalExtent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    point: list[AerialRefuellingPointPropertyType | None] = field(
        default_factory=list,
        metadata={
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
    extension: list[AerialRefuellingAnchorType.Extension] = field(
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
