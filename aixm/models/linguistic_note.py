from __future__ import annotations

from dataclasses import dataclass

from aixm.models.linguistic_note_type import LinguisticNoteType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LinguisticNote(LinguisticNoteType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
