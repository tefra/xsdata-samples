from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_direction_turn_type import CodeDirectionTurnType
from aixm.models.code_level_type import CodeLevelType
from aixm.models.code_rnptype import CodeRnptype
from aixm.models.code_route_designator_suffix_type import (
    CodeRouteDesignatorSuffixType,
)
from aixm.models.code_route_navigation_type import CodeRouteNavigationType
from aixm.models.code_route_segment_path_type import CodeRouteSegmentPathType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.curve_property_type_2 import CurvePropertyType2
from aixm.models.en_route_segment_point_property_type import (
    EnRouteSegmentPointPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.obstacle_assessment_area_property_type import (
    ObstacleAssessmentAreaPropertyType,
)
from aixm.models.route_availability_property_type import (
    RouteAvailabilityPropertyType,
)
from aixm.models.route_property_type import RoutePropertyType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteSegmentTimeSliceType(AbstractAixmtimeSliceType):
    level: CodeLevelType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    upper_limit: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "upperLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    upper_limit_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "upperLimitReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lower_limit: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "lowerLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lower_limit_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "lowerLimitReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_obstacle_clearance_altitude: ValDistanceVerticalType | None = (
        field(
            default=None,
            metadata={
                "name": "minimumObstacleClearanceAltitude",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    path_type: CodeRouteSegmentPathType | None = field(
        default=None,
        metadata={
            "name": "pathType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    true_track: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "trueTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_track: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "magneticTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    reverse_true_track: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "reverseTrueTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    reverse_magnetic_track: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "reverseMagneticTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    length: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width_left: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "widthLeft",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width_right: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "widthRight",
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
    signal_gap: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "signalGap",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_enroute_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumEnrouteAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_crossing_at_end: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumCrossingAtEnd",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_crossing_at_end_reference: CodeVerticalReferenceType | None = (
        field(
            default=None,
            metadata={
                "name": "minimumCrossingAtEndReference",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    maximum_crossing_at_end: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "maximumCrossingAtEnd",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    maximum_crossing_at_end_reference: CodeVerticalReferenceType | None = (
        field(
            default=None,
            metadata={
                "name": "maximumCrossingAtEndReference",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    navigation_type: CodeRouteNavigationType | None = field(
        default=None,
        metadata={
            "name": "navigationType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    required_navigation_performance: CodeRnptype | None = field(
        default=None,
        metadata={
            "name": "requiredNavigationPerformance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator_suffix: CodeRouteDesignatorSuffixType | None = field(
        default=None,
        metadata={
            "name": "designatorSuffix",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    start: EnRouteSegmentPointPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    route_formed: RoutePropertyType | None = field(
        default=None,
        metadata={
            "name": "routeFormed",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    evaluation_area: ObstacleAssessmentAreaPropertyType | None = field(
        default=None,
        metadata={
            "name": "evaluationArea",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    curve_extent: CurvePropertyType2 | None = field(
        default=None,
        metadata={
            "name": "curveExtent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    end: EnRouteSegmentPointPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[RouteAvailabilityPropertyType | None] = field(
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
    extension: list[RouteSegmentTimeSliceType.Extension] = field(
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
