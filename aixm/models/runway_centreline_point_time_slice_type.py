from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_runway_point_role_type import CodeRunwayPointRoleType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.navaid_equipment_distance_property_type import (
    NavaidEquipmentDistancePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_declared_distance_property_type import (
    RunwayDeclaredDistancePropertyType,
)
from aixm.models.runway_direction_property_type import (
    RunwayDirectionPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayCentrelinePointTimeSliceType(AbstractAixmtimeSliceType):
    role: CodeRunwayPointRoleType | None = field(
        default=None,
        metadata={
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
    location: ElevatedPointPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    on_runway: RunwayDirectionPropertyType | None = field(
        default=None,
        metadata={
            "name": "onRunway",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    associated_declared_distance: list[
        RunwayDeclaredDistancePropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "associatedDeclaredDistance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    navaid_equipment: list[NavaidEquipmentDistancePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "navaidEquipment",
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
    extension: list[RunwayCentrelinePointTimeSliceType.Extension] = field(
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
