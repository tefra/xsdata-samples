from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.linguistic_note import LinguisticNote

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LinguisticNotePropertyType(AbstractAixmpropertyType):
    linguistic_note: LinguisticNote | None = field(
        metadata={
            "name": "LinguisticNote",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
