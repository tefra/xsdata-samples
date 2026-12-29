from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cnf import CtCnf
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_frame_pr import CtFramePr
from ooxml.models.ct_ind import CtInd
from ooxml.models.ct_jc import CtJc
from ooxml.models.ct_num_pr import CtNumPr
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_pbdr import CtPbdr
from ooxml.models.ct_shd import CtShd
from ooxml.models.ct_spacing import CtSpacing
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_tabs import CtTabs
from ooxml.models.ct_text_alignment import CtTextAlignment
from ooxml.models.ct_text_direction import CtTextDirection
from ooxml.models.ct_textbox_tight_wrap import CtTextboxTightWrap

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPprBase:
    class Meta:
        name = "CT_PPrBase"

    p_style: CtString2 | None = field(
        default=None,
        metadata={
            "name": "pStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    keep_next: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "keepNext",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    keep_lines: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "keepLines",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    page_break_before: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "pageBreakBefore",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    frame_pr: CtFramePr | None = field(
        default=None,
        metadata={
            "name": "framePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    widow_control: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "widowControl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_pr: CtNumPr | None = field(
        default=None,
        metadata={
            "name": "numPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_line_numbers: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressLineNumbers",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    p_bdr: CtPbdr | None = field(
        default=None,
        metadata={
            "name": "pBdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    shd: CtShd | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tabs: CtTabs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_auto_hyphens: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressAutoHyphens",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    kinsoku: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    word_wrap: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "wordWrap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    overflow_punct: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "overflowPunct",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    top_line_punct: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "topLinePunct",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    auto_space_de: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "autoSpaceDE",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    auto_space_dn: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "autoSpaceDN",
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
    adjust_right_ind: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "adjustRightInd",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    snap_to_grid: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "snapToGrid",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    spacing: CtSpacing | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ind: CtInd | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    contextual_spacing: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "contextualSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mirror_indents: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "mirrorIndents",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_overlap: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressOverlap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    jc: CtJc | None = field(
        default=None,
        metadata={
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
    text_alignment: CtTextAlignment | None = field(
        default=None,
        metadata={
            "name": "textAlignment",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    textbox_tight_wrap: CtTextboxTightWrap | None = field(
        default=None,
        metadata={
            "name": "textboxTightWrap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    outline_lvl: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "outlineLvl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    div_id: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "divId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    cnf_style: CtCnf | None = field(
        default=None,
        metadata={
            "name": "cnfStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
