from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_note_purpose_type import CodeNotePurposeType
from aixm.models.linguistic_note_property_type import (
    LinguisticNotePropertyType,
)
from aixm.models.text_property_name_type import TextPropertyNameType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NoteType(AbstractAixmobjectType):
    property_name: TextPropertyNameType | None = field(
        default=None,
        metadata={
            "name": "propertyName",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    purpose: CodeNotePurposeType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    translated_note: list[LinguisticNotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "translatedNote",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[NoteType.Extension] = field(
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
