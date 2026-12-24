from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_properties_with_schedule_type import (
    AbstractPropertiesWithScheduleType,
)
from aixm.models.code_colour_type import CodeColourType
from aixm.models.code_status_construction_type import (
    CodeStatusConstructionType,
)
from aixm.models.code_vertical_structure_marking_type import (
    CodeVerticalStructureMarkingType,
)
from aixm.models.code_vertical_structure_material_type import (
    CodeVerticalStructureMaterialType,
)
from aixm.models.code_vertical_structure_type import CodeVerticalStructureType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.elevated_curve_property_type import ElevatedCurvePropertyType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.elevated_surface_property_type import (
    ElevatedSurfacePropertyType,
)
from aixm.models.light_element_property_type import LightElementPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.timesheet_property_type import TimesheetPropertyType
from aixm.models.val_distance_type import ValDistanceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructurePartType(AbstractPropertiesWithScheduleType):
    time_interval: list[TimesheetPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "timeInterval",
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
    special_date_authority: list[OrganisationAuthorityPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "specialDateAuthority",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    vertical_extent: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "verticalExtent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_extent_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "verticalExtentAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeVerticalStructureType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    construction_status: CodeStatusConstructionType | None = field(
        default=None,
        metadata={
            "name": "constructionStatus",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marking_pattern: CodeVerticalStructureMarkingType | None = field(
        default=None,
        metadata={
            "name": "markingPattern",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marking_first_colour: CodeColourType | None = field(
        default=None,
        metadata={
            "name": "markingFirstColour",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marking_second_colour: CodeColourType | None = field(
        default=None,
        metadata={
            "name": "markingSecondColour",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    mobile: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    frangible: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    visible_material: CodeVerticalStructureMaterialType | None = field(
        default=None,
        metadata={
            "name": "visibleMaterial",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator: TextDesignatorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    horizontal_projection_surface_extent_or_horizontal_projection_linear_extent_or_horizontal_projection_location: (
        ElevatedSurfacePropertyType
        | ElevatedCurvePropertyType
        | ElevatedPointPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "horizontalProjection_surfaceExtent",
                    "type": ElevatedSurfacePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "horizontalProjection_linearExtent",
                    "type": ElevatedCurvePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "horizontalProjection_location",
                    "type": ElevatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    lighting: list[LightElementPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[VerticalStructurePartType.Extension] = field(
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
