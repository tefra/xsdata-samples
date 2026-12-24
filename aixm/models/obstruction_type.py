from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.altitude_adjustment_property_type import (
    AltitudeAdjustmentPropertyType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.obstacle_placement_property_type import (
    ObstaclePlacementPropertyType,
)
from aixm.models.val_angle_type import ValAngleType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.vertical_structure_property_type import (
    VerticalStructurePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstructionType(AbstractAixmobjectType):
    required_clearance: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "requiredClearance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surface_penetration: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "surfacePenetration",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    slope_penetration: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "slopePenetration",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    controlling: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    close_in: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "closeIn",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    the_vertical_structure: VerticalStructurePropertyType | None = field(
        default=None,
        metadata={
            "name": "theVerticalStructure",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    adjustment: list[AltitudeAdjustmentPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obstacle_placement: list[ObstaclePlacementPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "obstaclePlacement",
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
    extension: list[ObstructionType.Extension] = field(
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
