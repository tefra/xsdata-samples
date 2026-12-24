from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_surface_contamination_type import (
    AbstractSurfaceContaminationType,
)
from aixm.models.code_friction_device_type import CodeFrictionDeviceType
from aixm.models.code_friction_estimate_type import CodeFrictionEstimateType
from aixm.models.code_side_type import CodeSideType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.date_time_type import DateTimeType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.ridge_property_type import RidgePropertyType
from aixm.models.surface_contamination_layer_property_type import (
    SurfaceContaminationLayerPropertyType,
)
from aixm.models.time_type_2 import TimeType2
from aixm.models.val_depth_type import ValDepthType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_friction_type import ValFrictionType
from aixm.models.val_percent_type import ValPercentType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayContaminationType(AbstractSurfaceContaminationType):
    observation_time: DateTimeType | None = field(
        default=None,
        metadata={
            "name": "observationTime",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    depth: ValDepthType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    friction_coefficient: ValFrictionType | None = field(
        default=None,
        metadata={
            "name": "frictionCoefficient",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    friction_estimation: CodeFrictionEstimateType | None = field(
        default=None,
        metadata={
            "name": "frictionEstimation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    friction_device: CodeFrictionDeviceType | None = field(
        default=None,
        metadata={
            "name": "frictionDevice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obscured_lights: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "obscuredLights",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    further_clearance_time: TimeType2 | None = field(
        default=None,
        metadata={
            "name": "furtherClearanceTime",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    further_total_clearance: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "furtherTotalClearance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    next_observation_time: DateTimeType | None = field(
        default=None,
        metadata={
            "name": "nextObservationTime",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    proportion: ValPercentType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    critical_ridge: list[RidgePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "criticalRidge",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    layer: list[SurfaceContaminationLayerPropertyType | None] = field(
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
    cleared_length: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "clearedLength",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    cleared_width: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "clearedWidth",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    cleared_side: CodeSideType | None = field(
        default=None,
        metadata={
            "name": "clearedSide",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    further_clearance_length: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "furtherClearanceLength",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    further_clearance_width: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "furtherClearanceWidth",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obscured_lights_side: CodeSideType | None = field(
        default=None,
        metadata={
            "name": "obscuredLightsSide",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    cleared_length_begin: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "clearedLengthBegin",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    taxiway_available: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "taxiwayAvailable",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    apron_available: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "apronAvailable",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[RunwayContaminationType.Extension] = field(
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
