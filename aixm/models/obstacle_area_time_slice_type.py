from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_obstacle_area_type import CodeObstacleAreaType
from aixm.models.code_obstacle_assessment_surface_type import (
    CodeObstacleAssessmentSurfaceType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)
from aixm.models.runway_direction_property_type import (
    RunwayDirectionPropertyType,
)
from aixm.models.surface_property_type_2 import SurfacePropertyType2
from aixm.models.vertical_structure_property_type import (
    VerticalStructurePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstacleAreaTimeSliceType(AbstractAixmtimeSliceType):
    type_value: CodeObstacleAreaType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obstruction_id_surface_condition: (
        CodeObstacleAssessmentSurfaceType | None
    ) = field(
        default=None,
        metadata={
            "name": "obstructionIdSurfaceCondition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    reference_owner_organisation_or_reference_owner_runway_or_reference_owner_airport: (
        OrganisationAuthorityPropertyType
        | RunwayDirectionPropertyType
        | AirportHeliportPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "reference_ownerOrganisation",
                    "type": OrganisationAuthorityPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "reference_ownerRunway",
                    "type": RunwayDirectionPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "reference_ownerAirport",
                    "type": AirportHeliportPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    surface_extent: SurfacePropertyType2 | None = field(
        default=None,
        metadata={
            "name": "surfaceExtent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obstacle: list[VerticalStructurePropertyType | None] = field(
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
    extension: list[ObstacleAreaTimeSliceType.Extension] = field(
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
