from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_glossary_document import CtGlossaryDocument

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class GlossaryDocument(CtGlossaryDocument):
    class Meta:
        name = "glossaryDocument"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
