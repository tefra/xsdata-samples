from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aircraft_stand_contamination_property_type import (
    AircraftStandContaminationPropertyType,
)
from aixm.models.apron_area_availability_property_type import (
    ApronAreaAvailabilityPropertyType,
)
from aixm.models.apron_element_property_type import ApronElementPropertyType
from aixm.models.code_aircraft_stand_type import CodeAircraftStandType
from aixm.models.code_visual_docking_guidance_type import (
    CodeVisualDockingGuidanceType,
)
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.elevated_surface_property_type import (
    ElevatedSurfacePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.surface_characteristics_property_type import (
    SurfaceCharacteristicsPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftStandTimeSliceType(AbstractAixmtimeSliceType):
    designator: TextDesignatorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeAircraftStandType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    visual_docking_system: CodeVisualDockingGuidanceType | None = field(
        default=None,
        metadata={
            "name": "visualDockingSystem",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surface_properties: SurfaceCharacteristicsPropertyType | None = field(
        default=None,
        metadata={
            "name": "surfaceProperties",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    location: ElevatedPointPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    apron_location: ApronElementPropertyType | None = field(
        default=None,
        metadata={
            "name": "apronLocation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent: ElevatedSurfacePropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    contaminant: list[AircraftStandContaminationPropertyType | None] = field(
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
    availability: list[ApronAreaAvailabilityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[AircraftStandTimeSliceType.Extension] = field(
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
