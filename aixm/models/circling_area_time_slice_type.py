from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.approach_condition_property_type import (
    ApproachConditionPropertyType,
)
from aixm.models.instrument_approach_procedure_property_type import (
    InstrumentApproachProcedurePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.obstacle_assessment_area_property_type import (
    ObstacleAssessmentAreaPropertyType,
)
from aixm.models.surface_property_type_2 import SurfacePropertyType2

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CirclingAreaTimeSliceType(AbstractAixmtimeSliceType):
    extent: SurfacePropertyType2 | None = field(
        default=None,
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
    condition: list[ApproachConditionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    aircraft_category: AircraftCharacteristicPropertyType | None = field(
        default=None,
        metadata={
            "name": "aircraftCategory",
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
    extension: list[CirclingAreaTimeSliceType.Extension] = field(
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
