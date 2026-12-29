from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextListStyle:
    class Meta:
        name = "CT_TextListStyle"

    def_ppr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "defPPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl1p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl1pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl2p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl2pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl3p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl3pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl4p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl4pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl5p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl5pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl6p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl6pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl7p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl7pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl8p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl8pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lvl9p_pr: CtTextParagraphProperties | None = field(
        default=None,
        metadata={
            "name": "lvl9pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
