from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_columns import CtColumns
from ooxml.models.ct_doc_grid import CtDocGrid
from ooxml.models.ct_edn_props import CtEdnProps
from ooxml.models.ct_ftn_props import CtFtnProps
from ooxml.models.ct_hdr_ftr_ref import CtHdrFtrRef
from ooxml.models.ct_line_number import CtLineNumber
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_page_borders import CtPageBorders
from ooxml.models.ct_page_mar import CtPageMar
from ooxml.models.ct_page_number import CtPageNumber
from ooxml.models.ct_page_sz import CtPageSz
from ooxml.models.ct_paper_source import CtPaperSource
from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.ct_sect_pr_change import CtSectPrChange
from ooxml.models.ct_sect_type import CtSectType
from ooxml.models.ct_text_direction import CtTextDirection
from ooxml.models.ct_vertical_jc import CtVerticalJc

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSectPr:
    class Meta:
        name = "CT_SectPr"

    header_reference_or_footer_reference: list[
        CtSectPr.HeaderReference | CtSectPr.FooterReference
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "headerReference",
                    "type": ForwardRef("CtSectPr.HeaderReference"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                    "max_occurs": 6,
                },
                {
                    "name": "footerReference",
                    "type": ForwardRef("CtSectPr.FooterReference"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                    "max_occurs": 6,
                },
            ),
            "max_occurs": 6,
        },
    )
    footnote_pr: CtFtnProps | None = field(
        default=None,
        metadata={
            "name": "footnotePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    endnote_pr: CtEdnProps | None = field(
        default=None,
        metadata={
            "name": "endnotePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    type_value: CtSectType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    pg_sz: CtPageSz | None = field(
        default=None,
        metadata={
            "name": "pgSz",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    pg_mar: CtPageMar | None = field(
        default=None,
        metadata={
            "name": "pgMar",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    paper_src: CtPaperSource | None = field(
        default=None,
        metadata={
            "name": "paperSrc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    pg_borders: CtPageBorders | None = field(
        default=None,
        metadata={
            "name": "pgBorders",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ln_num_type: CtLineNumber | None = field(
        default=None,
        metadata={
            "name": "lnNumType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    pg_num_type: CtPageNumber | None = field(
        default=None,
        metadata={
            "name": "pgNumType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    cols: CtColumns | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    form_prot: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "formProt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    v_align: CtVerticalJc | None = field(
        default=None,
        metadata={
            "name": "vAlign",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_endnote: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noEndnote",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    title_pg: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "titlePg",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    text_direction: CtTextDirection | None = field(
        default=None,
        metadata={
            "name": "textDirection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    bidi: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    rtl_gutter: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "rtlGutter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    doc_grid: CtDocGrid | None = field(
        default=None,
        metadata={
            "name": "docGrid",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    printer_settings: CtRel2 | None = field(
        default=None,
        metadata={
            "name": "printerSettings",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    sect_pr_change: CtSectPrChange | None = field(
        default=None,
        metadata={
            "name": "sectPrChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    rsid_rpr: bytes | None = field(
        default=None,
        metadata={
            "name": "rsidRPr",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )
    rsid_del: bytes | None = field(
        default=None,
        metadata={
            "name": "rsidDel",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )
    rsid_r: bytes | None = field(
        default=None,
        metadata={
            "name": "rsidR",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )
    rsid_sect: bytes | None = field(
        default=None,
        metadata={
            "name": "rsidSect",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )

    @dataclass(kw_only=True)
    class HeaderReference(CtHdrFtrRef):
        pass

    @dataclass(kw_only=True)
    class FooterReference(CtHdrFtrRef):
        pass
