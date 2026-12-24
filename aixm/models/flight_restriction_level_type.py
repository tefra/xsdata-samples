from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestrictionLevelType(AbstractAixmobjectType):
    upper_level: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "upperLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    upper_level_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "upperLevelReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lower_level: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "lowerLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lower_level_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "lowerLevelReference",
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
    extension: list[FlightRestrictionLevelType.Extension] = field(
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
