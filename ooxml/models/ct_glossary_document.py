from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_doc_parts import CtDocParts
from ooxml.models.ct_document_base import CtDocumentBase

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtGlossaryDocument(CtDocumentBase):
    class Meta:
        name = "CT_GlossaryDocument"

    doc_parts: CtDocParts | None = field(
        default=None,
        metadata={
            "name": "docParts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
