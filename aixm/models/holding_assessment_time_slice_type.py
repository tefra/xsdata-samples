from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.holding_pattern_property_type import (
    HoldingPatternPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.obstacle_assessment_area_property_type import (
    ObstacleAssessmentAreaPropertyType,
)
from aixm.models.segment_point_property_type import SegmentPointPropertyType
from aixm.models.text_name_type import TextNameType
from aixm.models.unplanned_holding_property_type import (
    UnplannedHoldingPropertyType,
)
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_speed_type import ValSpeedType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingAssessmentTimeSliceType(AbstractAixmtimeSliceType):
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
    pattern_template: TextNameType | None = field(
        default=None,
        metadata={
            "name": "patternTemplate",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    turbulent_air: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "turbulentAir",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    leg_length_toward: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "legLengthToward",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    leg_length_away: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "legLengthAway",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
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
    unplanned_holding: UnplannedHoldingPropertyType | None = field(
        default=None,
        metadata={
            "name": "unplannedHolding",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    assessed_holding_pattern: HoldingPatternPropertyType | None = field(
        default=None,
        metadata={
            "name": "assessedHoldingPattern",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obstacle_assessment: list[ObstacleAssessmentAreaPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "obstacleAssessment",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[HoldingAssessmentTimeSliceType.Extension] = field(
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
