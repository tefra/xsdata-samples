from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.angle_indication_property_type import (
    AngleIndicationPropertyType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.note_property_type import NotePropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AngleUseType(AbstractAixmobjectType):
    along_course_guidance: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "alongCourseGuidance",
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
    the_angle_indication: AngleIndicationPropertyType | None = field(
        default=None,
        metadata={
            "name": "theAngleIndication",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    extension: list[AngleUseType.Extension] = field(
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
