from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_field_1 import CtTextField1
from ooxml.models.ct_text_line_break import CtTextLineBreak
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextParagraph:
    class Meta:
        name = "CT_TextParagraph"

    p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    r_or_br_or_fld: list[CtRegularTextRun | CtTextLineBreak | CtTextField1] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "r",
                        "type": CtRegularTextRun,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                    {
                        "name": "br",
                        "type": CtTextLineBreak,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                    {
                        "name": "fld",
                        "type": CtTextField1,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                ),
            },
        )
    )
    end_para_rpr: CtTextCharacterProperties | None = field(
        default=None,
        metadata={
            "name": "endParaRPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
