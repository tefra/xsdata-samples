from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_doc_part import CtDocPart

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocParts:
    class Meta:
        name = "CT_DocParts"

    doc_part: list[CtDocPart] = field(
        default_factory=list,
        metadata={
            "name": "docPart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_occurs": 1,
        },
    )
