from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.angle_indication_property_type import (
    AngleIndicationPropertyType,
)
from aixm.models.approach_condition_property_type import (
    ApproachConditionPropertyType,
)
from aixm.models.code_altitude_use_type import CodeAltitudeUseType
from aixm.models.code_course_type import CodeCourseType
from aixm.models.code_direction_reference_type import (
    CodeDirectionReferenceType,
)
from aixm.models.code_direction_turn_type import CodeDirectionTurnType
from aixm.models.code_missed_approach_type import CodeMissedApproachType
from aixm.models.code_rnptype import CodeRnptype
from aixm.models.code_segment_path_type import CodeSegmentPathType
from aixm.models.code_segment_termination_type import (
    CodeSegmentTerminationType,
)
from aixm.models.code_speed_reference_type import CodeSpeedReferenceType
from aixm.models.code_trajectory_type import CodeTrajectoryType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.curve_property_type_2 import CurvePropertyType2
from aixm.models.distance_indication_property_type import (
    DistanceIndicationPropertyType,
)
from aixm.models.holding_use_property_type import HoldingUsePropertyType
from aixm.models.instrument_approach_procedure_property_type import (
    InstrumentApproachProcedurePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.obstacle_assessment_area_property_type import (
    ObstacleAssessmentAreaPropertyType,
)
from aixm.models.terminal_segment_point_property_type import (
    TerminalSegmentPointPropertyType,
)
from aixm.models.val_angle_type import ValAngleType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_duration_type import ValDurationType
from aixm.models.val_speed_type import ValSpeedType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MissedApproachLegTimeSliceType(AbstractAixmtimeSliceType):
    end_condition_designator: CodeSegmentTerminationType | None = field(
        default=None,
        metadata={
            "name": "endConditionDesignator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    leg_path: CodeTrajectoryType | None = field(
        default=None,
        metadata={
            "name": "legPath",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    leg_type_arinc: CodeSegmentPathType | None = field(
        default=None,
        metadata={
            "name": "legTypeARINC",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    course: ValBearingType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    course_type: CodeCourseType | None = field(
        default=None,
        metadata={
            "name": "courseType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    course_direction: CodeDirectionReferenceType | None = field(
        default=None,
        metadata={
            "name": "courseDirection",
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
    speed_reference: CodeSpeedReferenceType | None = field(
        default=None,
        metadata={
            "name": "speedReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    speed_interpretation: CodeAltitudeUseType | None = field(
        default=None,
        metadata={
            "name": "speedInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    bank_angle: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "bankAngle",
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
    duration: ValDurationType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    procedure_turn_required: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "procedureTurnRequired",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    upper_limit_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "upperLimitAltitude",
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
    lower_limit_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "lowerLimitAltitude",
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
    altitude_interpretation: CodeAltitudeUseType | None = field(
        default=None,
        metadata={
            "name": "altitudeInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    altitude_override_atc: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "altitudeOverrideATC",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    altitude_override_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "altitudeOverrideReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_angle: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "verticalAngle",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    start_point: TerminalSegmentPointPropertyType | None = field(
        default=None,
        metadata={
            "name": "startPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    end_point: TerminalSegmentPointPropertyType | None = field(
        default=None,
        metadata={
            "name": "endPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    trajectory: CurvePropertyType2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    arc_centre: TerminalSegmentPointPropertyType | None = field(
        default=None,
        metadata={
            "name": "arcCentre",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    angle: AngleIndicationPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    distance: DistanceIndicationPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    aircraft_category: list[AircraftCharacteristicPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "aircraftCategory",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    holding: HoldingUsePropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    design_surface: list[ObstacleAssessmentAreaPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "designSurface",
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
    approach: InstrumentApproachProcedurePropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeMissedApproachType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    threshold_after_mapt: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "thresholdAfterMAPT",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    height_mapt: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "heightMAPT",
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
    condition: list[ApproachConditionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[MissedApproachLegTimeSliceType.Extension] = field(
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
