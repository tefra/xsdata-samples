from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_body import CtBody
from ooxml.models.ct_document_base import CtDocumentBase
from ooxml.models.st_conformance_class import StConformanceClass

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocument(CtDocumentBase):
    class Meta:
        name = "CT_Document"

    body: CtBody | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    conformance: StConformanceClass | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
