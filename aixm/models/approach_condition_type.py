from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.altimeter_source_property_type import (
    AltimeterSourcePropertyType,
)
from aixm.models.circling_restriction_property_type import (
    CirclingRestrictionPropertyType,
)
from aixm.models.code_minima_final_approach_path_type import (
    CodeMinimaFinalApproachPathType,
)
from aixm.models.code_rnptype import CodeRnptype
from aixm.models.landing_takeoff_area_collection_property_type import (
    LandingTakeoffAreaCollectionPropertyType,
)
from aixm.models.minima_property_type import MinimaPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.obstacle_assessment_area_property_type import (
    ObstacleAssessmentAreaPropertyType,
)
from aixm.models.val_slope_type import ValSlopeType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachConditionType(AbstractAixmobjectType):
    final_approach_path: CodeMinimaFinalApproachPathType | None = field(
        default=None,
        metadata={
            "name": "finalApproachPath",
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
    climb_gradient: ValSlopeType | None = field(
        default=None,
        metadata={
            "name": "climbGradient",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_set: MinimaPropertyType | None = field(
        default=None,
        metadata={
            "name": "minimumSet",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    circling_restriction: list[CirclingRestrictionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "circlingRestriction",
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
    landing_area: list[LandingTakeoffAreaCollectionPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "landingArea",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    altimeter: AltimeterSourcePropertyType | None = field(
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
    extension: list[ApproachConditionType.Extension] = field(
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
