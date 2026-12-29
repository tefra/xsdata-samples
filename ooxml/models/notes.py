from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_notes_slide import CtNotesSlide

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class Notes(CtNotesSlide):
    class Meta:
        name = "notes"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
