from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_colour_type import CodeColourType
from aixm.models.code_light_intensity_type import CodeLightIntensityType
from aixm.models.code_protect_area_section_type import (
    CodeProtectAreaSectionType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.ground_lighting_availability_property_type import (
    GroundLightingAvailabilityPropertyType,
)
from aixm.models.light_element_property_type import LightElementPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_protect_area_property_type import (
    RunwayProtectAreaPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayProtectAreaLightSystemTimeSliceType(AbstractAixmtimeSliceType):
    emergency_lighting: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "emergencyLighting",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    intensity_level: CodeLightIntensityType | None = field(
        default=None,
        metadata={
            "name": "intensityLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    colour: CodeColourType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    element: list[LightElementPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[GroundLightingAvailabilityPropertyType | None] = field(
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
    position: CodeProtectAreaSectionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lighted_area: RunwayProtectAreaPropertyType | None = field(
        default=None,
        metadata={
            "name": "lightedArea",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[RunwayProtectAreaLightSystemTimeSliceType.Extension] = (
        field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            },
        )
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
