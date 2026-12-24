from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_course_type import CodeCourseType
from aixm.models.code_direction_turn_type import CodeDirectionTurnType
from aixm.models.code_holding_usage_type import CodeHoldingUsageType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.curve_property_type_2 import CurvePropertyType2
from aixm.models.holding_pattern_distance_property_type import (
    HoldingPatternDistancePropertyType,
)
from aixm.models.holding_pattern_duration_property_type import (
    HoldingPatternDurationPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.segment_point_property_type import SegmentPointPropertyType
from aixm.models.text_instruction_type import TextInstructionType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_speed_type import ValSpeedType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingPatternTimeSliceType(AbstractAixmtimeSliceType):
    type_value: CodeHoldingUsageType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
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
    speed_limit: ValSpeedType | None = field(
        default=None,
        metadata={
            "name": "speedLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    instruction: TextInstructionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    non_standard_holding: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "nonStandardHolding",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    outbound_leg_span_end_point_or_outbound_leg_span_end_distance_or_outbound_leg_span_end_time: (
        SegmentPointPropertyType
        | HoldingPatternDistancePropertyType
        | HoldingPatternDurationPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "outboundLegSpan_endPoint",
                    "type": SegmentPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "outboundLegSpan_endDistance",
                    "type": HoldingPatternDistancePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "outboundLegSpan_endTime",
                    "type": HoldingPatternDurationPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    holding_point: SegmentPointPropertyType | None = field(
        default=None,
        metadata={
            "name": "holdingPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent: CurvePropertyType2 | None = field(
        default=None,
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
    extension: list[HoldingPatternTimeSliceType.Extension] = field(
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
