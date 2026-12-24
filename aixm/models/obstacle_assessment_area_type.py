from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.code_obstacle_assessment_surface_type import (
    CodeObstacleAssessmentSurfaceType,
)
from aixm.models.code_obstruction_id_surface_zone_type import (
    CodeObstructionIdSurfaceZoneType,
)
from aixm.models.curve_property_type_2 import CurvePropertyType2
from aixm.models.no_number_type import NoNumberType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.obstruction_property_type import ObstructionPropertyType
from aixm.models.surface_property_type_2 import SurfacePropertyType2
from aixm.models.text_name_type import TextNameType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_slope_type import ValSlopeType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstacleAssessmentAreaType(AbstractAixmobjectType):
    type_value: CodeObstacleAssessmentSurfaceType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    section_number: NoNumberType | None = field(
        default=None,
        metadata={
            "name": "sectionNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    slope: ValSlopeType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    assessed_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "assessedAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    slope_lower_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "slopeLowerAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    gradient_low_high: ValSlopeType | None = field(
        default=None,
        metadata={
            "name": "gradientLowHigh",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surface_zone: CodeObstructionIdSurfaceZoneType | None = field(
        default=None,
        metadata={
            "name": "surfaceZone",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    safety_regulation: TextNameType | None = field(
        default=None,
        metadata={
            "name": "safetyRegulation",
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
    significant_obstacle: list[ObstructionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "significantObstacle",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surface: SurfacePropertyType2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    starting_curve: CurvePropertyType2 | None = field(
        default=None,
        metadata={
            "name": "startingCurve",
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
    extension: list[ObstacleAssessmentAreaType.Extension] = field(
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
