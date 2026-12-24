from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_approach_guidance_type import CodeApproachGuidanceType
from aixm.models.code_direction_turn_type import CodeDirectionTurnType
from aixm.models.code_lighting_jartype import CodeLightingJartype
from aixm.models.code_marking_condition_type import CodeMarkingConditionType
from aixm.models.code_runway_marking_type import CodeRunwayMarkingType
from aixm.models.manoeuvring_area_availability_property_type import (
    ManoeuvringAreaAvailabilityPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_element_property_type import RunwayElementPropertyType
from aixm.models.runway_property_type import RunwayPropertyType
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.val_angle_type import ValAngleType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_slope_type import ValSlopeType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayDirectionTimeSliceType(AbstractAixmtimeSliceType):
    designator: TextDesignatorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    true_bearing: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "trueBearing",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    true_bearing_accuracy: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "trueBearingAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_bearing: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "magneticBearing",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    pattern_vfr: CodeDirectionTurnType | None = field(
        default=None,
        metadata={
            "name": "patternVFR",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    slope_tdz: ValSlopeType | None = field(
        default=None,
        metadata={
            "name": "slopeTDZ",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    elevation_tdz: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "elevationTDZ",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    elevation_tdzaccuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "elevationTDZAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    approach_marking_type: CodeRunwayMarkingType | None = field(
        default=None,
        metadata={
            "name": "approachMarkingType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    approach_marking_condition: CodeMarkingConditionType | None = field(
        default=None,
        metadata={
            "name": "approachMarkingCondition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    class_lighting_jar: CodeLightingJartype | None = field(
        default=None,
        metadata={
            "name": "classLightingJAR",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    precision_approach_guidance: CodeApproachGuidanceType | None = field(
        default=None,
        metadata={
            "name": "precisionApproachGuidance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    used_runway: RunwayPropertyType | None = field(
        default=None,
        metadata={
            "name": "usedRunway",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    starting_element: RunwayElementPropertyType | None = field(
        default=None,
        metadata={
            "name": "startingElement",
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
    availability: list[ManoeuvringAreaAvailabilityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[RunwayDirectionTimeSliceType.Extension] = field(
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
