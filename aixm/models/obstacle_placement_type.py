from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_side_type import CodeSideType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.text_name_type import TextNameType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_distance_type import ValDistanceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstaclePlacementType(AbstractAixmobjectType):
    obstacle_bearing: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "obstacleBearing",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obstacle_distance: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "obstacleDistance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    point_type: TextNameType | None = field(
        default=None,
        metadata={
            "name": "pointType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    obstacle_placement: CodeSideType | None = field(
        default=None,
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
    extension: list[ObstaclePlacementType.Extension] = field(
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
