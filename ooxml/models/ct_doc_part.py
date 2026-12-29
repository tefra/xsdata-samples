from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_body import CtBody
from ooxml.models.ct_doc_part_pr import CtDocPartPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocPart:
    class Meta:
        name = "CT_DocPart"

    doc_part_pr: CtDocPartPr | None = field(
        default=None,
        metadata={
            "name": "docPartPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    doc_part_body: CtBody | None = field(
        default=None,
        metadata={
            "name": "docPartBody",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
