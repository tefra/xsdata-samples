from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextBody:
    class Meta:
        name = "CT_TextBody"

    body_pr: CtTextBodyProperties = field(
        metadata={
            "name": "bodyPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    lst_style: CtTextListStyle | None = field(
        default=None,
        metadata={
            "name": "lstStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    p: list[CtTextParagraph] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
            "min_occurs": 1,
        },
    )
