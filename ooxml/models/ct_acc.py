from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_acc_pr import CtAccPr
from ooxml.models.ct_bar_pr import CtBarPr
from ooxml.models.ct_bookmark import CtBookmark
from ooxml.models.ct_border_box_pr import CtBorderBoxPr
from ooxml.models.ct_box_pr import CtBoxPr
from ooxml.models.ct_br import CtBr
from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_custom_xml_pr import CtCustomXmlPr
from ooxml.models.ct_dpr import CtDpr
from ooxml.models.ct_drawing_3 import CtDrawing3
from ooxml.models.ct_empty_1 import CtEmpty1
from ooxml.models.ct_eq_arr_pr import CtEqArrPr
from ooxml.models.ct_fld_char import CtFldChar
from ooxml.models.ct_fpr import CtFpr
from ooxml.models.ct_ftn_edn_ref import CtFtnEdnRef
from ooxml.models.ct_func_pr import CtFuncPr
from ooxml.models.ct_group_chr_pr import CtGroupChrPr
from ooxml.models.ct_lim_low_pr import CtLimLowPr
from ooxml.models.ct_lim_upp_pr import CtLimUppPr
from ooxml.models.ct_markup import CtMarkup
from ooxml.models.ct_markup_range import CtMarkupRange
from ooxml.models.ct_move_bookmark import CtMoveBookmark
from ooxml.models.ct_mpr import CtMpr
from ooxml.models.ct_nary_pr import CtNaryPr
from ooxml.models.ct_object import CtObject
from ooxml.models.ct_omath_arg_pr import CtOmathArgPr
from ooxml.models.ct_omath_para_pr import CtOmathParaPr
from ooxml.models.ct_perm import CtPerm
from ooxml.models.ct_perm_start import CtPermStart
from ooxml.models.ct_phant_pr import CtPhantPr
from ooxml.models.ct_picture_4 import CtPicture4
from ooxml.models.ct_proof_err import CtProofErr
from ooxml.models.ct_ptab import CtPtab
from ooxml.models.ct_rad_pr import CtRadPr
from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.ct_rpr_1 import CtRpr1
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_ruby_pr import CtRubyPr
from ooxml.models.ct_sdt_end_pr import CtSdtEndPr
from ooxml.models.ct_sdt_pr import CtSdtPr
from ooxml.models.ct_smart_tag_pr_1 import CtSmartTagPr1
from ooxml.models.ct_spre_pr import CtSprePr
from ooxml.models.ct_ssub_pr import CtSsubPr
from ooxml.models.ct_ssub_sup_pr import CtSsubSupPr
from ooxml.models.ct_ssup_pr import CtSsupPr
from ooxml.models.ct_sym import CtSym
from ooxml.models.ct_text_1 import CtText1
from ooxml.models.ct_text_2 import CtText2
from ooxml.models.ct_track_change import CtTrackChange
from ooxml.models.st_direction_2 import StDirection2
from ooxml.models.st_on_off1 import StOnOff1


@dataclass(kw_only=True)
class CtMr:
    class Meta:
        name = "CT_MR"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    e: list[CtOmathArg] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class CtAcc:
    class Meta:
        name = "CT_Acc"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    acc_pr: CtAccPr | None = field(
        default=None,
        metadata={
            "name": "accPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtBar:
    class Meta:
        name = "CT_Bar"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    bar_pr: CtBarPr | None = field(
        default=None,
        metadata={
            "name": "barPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtBorderBox:
    class Meta:
        name = "CT_BorderBox"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    border_box_pr: CtBorderBoxPr | None = field(
        default=None,
        metadata={
            "name": "borderBoxPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtBox:
    class Meta:
        name = "CT_Box"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    box_pr: CtBoxPr | None = field(
        default=None,
        metadata={
            "name": "boxPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtD:
    class Meta:
        name = "CT_D"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    d_pr: CtDpr | None = field(
        default=None,
        metadata={
            "name": "dPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: list[CtOmathArg] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class CtEqArr:
    class Meta:
        name = "CT_EqArr"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    eq_arr_pr: CtEqArrPr | None = field(
        default=None,
        metadata={
            "name": "eqArrPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: list[CtOmathArg] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class CtF1:
    class Meta:
        name = "CT_F"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    f_pr: CtFpr | None = field(
        default=None,
        metadata={
            "name": "fPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    num: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    den: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtFunc:
    class Meta:
        name = "CT_Func"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    func_pr: CtFuncPr | None = field(
        default=None,
        metadata={
            "name": "funcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    f_name: CtOmathArg = field(
        metadata={
            "name": "fName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtGroupChr:
    class Meta:
        name = "CT_GroupChr"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    group_chr_pr: CtGroupChrPr | None = field(
        default=None,
        metadata={
            "name": "groupChrPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtLimLow:
    class Meta:
        name = "CT_LimLow"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    lim_low_pr: CtLimLowPr | None = field(
        default=None,
        metadata={
            "name": "limLowPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    lim: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtLimUpp:
    class Meta:
        name = "CT_LimUpp"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    lim_upp_pr: CtLimUppPr | None = field(
        default=None,
        metadata={
            "name": "limUppPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    lim: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtM:
    class Meta:
        name = "CT_M"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    m_pr: CtMpr | None = field(
        default=None,
        metadata={
            "name": "mPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    mr: list[CtMr] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class CtNary:
    class Meta:
        name = "CT_Nary"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    nary_pr: CtNaryPr | None = field(
        default=None,
        metadata={
            "name": "naryPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    sub: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    sup: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtOmathPara:
    class Meta:
        name = "CT_OMathPara"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    o_math_para_pr: CtOmathParaPr | None = field(
        default=None,
        metadata={
            "name": "oMathParaPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    o_math: list[CtOmath] = field(
        default_factory=list,
        metadata={
            "name": "oMath",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class CtPhant:
    class Meta:
        name = "CT_Phant"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    phant_pr: CtPhantPr | None = field(
        default=None,
        metadata={
            "name": "phantPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtR1:
    class Meta:
        name = "CT_R"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    r_pr: CtRpr1 | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    schemas_openxmlformats_org_wordprocessingml_2006_main_r_pr: (
        CtRpr2 | None
    ) = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtBr
        | CtR1.T
        | CtRel2
        | CtR1.DelText
        | CtR1.InstrText
        | CtR1.DelInstrText
        | CtR1.NoBreakHyphen
        | CtR1.SoftHyphen
        | CtR1.DayShort
        | CtR1.MonthShort
        | CtR1.YearShort
        | CtR1.DayLong
        | CtR1.MonthLong
        | CtR1.YearLong
        | CtR1.AnnotationRef
        | CtR1.FootnoteRef
        | CtR1.EndnoteRef
        | CtR1.Separator
        | CtR1.ContinuationSeparator
        | CtSym
        | CtR1.PgNum
        | CtR1.Cr
        | CtR1.Tab
        | CtObject
        | CtPicture4
        | CtFldChar
        | CtRuby
        | CtR1.FootnoteReference
        | CtR1.EndnoteReference
        | CtMarkup
        | CtDrawing3
        | CtPtab
        | CtR1.LastRenderedPageBreak
        | CtText1
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "br",
                    "type": CtBr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "t",
                    "type": ForwardRef("CtR1.T"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "contentPart",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "delText",
                    "type": ForwardRef("CtR1.DelText"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "instrText",
                    "type": ForwardRef("CtR1.InstrText"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "delInstrText",
                    "type": ForwardRef("CtR1.DelInstrText"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "noBreakHyphen",
                    "type": ForwardRef("CtR1.NoBreakHyphen"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "softHyphen",
                    "type": ForwardRef("CtR1.SoftHyphen"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dayShort",
                    "type": ForwardRef("CtR1.DayShort"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "monthShort",
                    "type": ForwardRef("CtR1.MonthShort"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "yearShort",
                    "type": ForwardRef("CtR1.YearShort"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dayLong",
                    "type": ForwardRef("CtR1.DayLong"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "monthLong",
                    "type": ForwardRef("CtR1.MonthLong"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "yearLong",
                    "type": ForwardRef("CtR1.YearLong"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "annotationRef",
                    "type": ForwardRef("CtR1.AnnotationRef"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "footnoteRef",
                    "type": ForwardRef("CtR1.FootnoteRef"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "endnoteRef",
                    "type": ForwardRef("CtR1.EndnoteRef"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "separator",
                    "type": ForwardRef("CtR1.Separator"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "continuationSeparator",
                    "type": ForwardRef("CtR1.ContinuationSeparator"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sym",
                    "type": CtSym,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "pgNum",
                    "type": ForwardRef("CtR1.PgNum"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cr",
                    "type": ForwardRef("CtR1.Cr"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tab",
                    "type": ForwardRef("CtR1.Tab"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "object",
                    "type": CtObject,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "pict",
                    "type": CtPicture4,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "fldChar",
                    "type": CtFldChar,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ruby",
                    "type": ForwardRef("CtRuby"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "footnoteReference",
                    "type": ForwardRef("CtR1.FootnoteReference"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "endnoteReference",
                    "type": ForwardRef("CtR1.EndnoteReference"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentReference",
                    "type": CtMarkup,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "drawing",
                    "type": CtDrawing3,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ptab",
                    "type": CtPtab,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "lastRenderedPageBreak",
                    "type": ForwardRef("CtR1.LastRenderedPageBreak"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "t",
                    "type": CtText1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class T(CtText2):
        pass

    @dataclass(kw_only=True)
    class DelText(CtText2):
        pass

    @dataclass(kw_only=True)
    class InstrText(CtText2):
        pass

    @dataclass(kw_only=True)
    class DelInstrText(CtText2):
        pass

    @dataclass(kw_only=True)
    class NoBreakHyphen(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class SoftHyphen(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class DayShort(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class MonthShort(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class YearShort(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class DayLong(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class MonthLong(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class YearLong(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class AnnotationRef(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class FootnoteRef(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class EndnoteRef(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Separator(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class ContinuationSeparator(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class PgNum(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Cr(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Tab(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class FootnoteReference(CtFtnEdnRef):
        pass

    @dataclass(kw_only=True)
    class EndnoteReference(CtFtnEdnRef):
        pass

    @dataclass(kw_only=True)
    class LastRenderedPageBreak(CtEmpty1):
        pass


@dataclass(kw_only=True)
class CtRad:
    class Meta:
        name = "CT_Rad"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    rad_pr: CtRadPr | None = field(
        default=None,
        metadata={
            "name": "radPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    deg: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtSpre:
    class Meta:
        name = "CT_SPre"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    s_pre_pr: CtSprePr | None = field(
        default=None,
        metadata={
            "name": "sPrePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    sub: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    sup: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtSsub:
    class Meta:
        name = "CT_SSub"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    s_sub_pr: CtSsubPr | None = field(
        default=None,
        metadata={
            "name": "sSubPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    sub: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtSsubSup:
    class Meta:
        name = "CT_SSubSup"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    s_sub_sup_pr: CtSsubSupPr | None = field(
        default=None,
        metadata={
            "name": "sSubSupPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    sub: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    sup: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtSsup:
    class Meta:
        name = "CT_SSup"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    s_sup_pr: CtSsupPr | None = field(
        default=None,
        metadata={
            "name": "sSupPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    e: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
    sup: CtOmathArg = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )


@dataclass(kw_only=True)
class CtR2:
    class Meta:
        name = "CT_R"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    r_pr: CtRpr2 | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtBr
        | CtR2.T
        | CtRel2
        | CtR2.DelText
        | CtR2.InstrText
        | CtR2.DelInstrText
        | CtR2.NoBreakHyphen
        | CtR2.SoftHyphen
        | CtR2.DayShort
        | CtR2.MonthShort
        | CtR2.YearShort
        | CtR2.DayLong
        | CtR2.MonthLong
        | CtR2.YearLong
        | CtR2.AnnotationRef
        | CtR2.FootnoteRef
        | CtR2.EndnoteRef
        | CtR2.Separator
        | CtR2.ContinuationSeparator
        | CtSym
        | CtR2.PgNum
        | CtR2.Cr
        | CtR2.Tab
        | CtObject
        | CtPicture4
        | CtFldChar
        | CtRuby
        | CtR2.FootnoteReference
        | CtR2.EndnoteReference
        | CtMarkup
        | CtDrawing3
        | CtPtab
        | CtR2.LastRenderedPageBreak
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "br",
                    "type": CtBr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "t",
                    "type": ForwardRef("CtR2.T"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "contentPart",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "delText",
                    "type": ForwardRef("CtR2.DelText"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "instrText",
                    "type": ForwardRef("CtR2.InstrText"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "delInstrText",
                    "type": ForwardRef("CtR2.DelInstrText"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "noBreakHyphen",
                    "type": ForwardRef("CtR2.NoBreakHyphen"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "softHyphen",
                    "type": ForwardRef("CtR2.SoftHyphen"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dayShort",
                    "type": ForwardRef("CtR2.DayShort"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "monthShort",
                    "type": ForwardRef("CtR2.MonthShort"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "yearShort",
                    "type": ForwardRef("CtR2.YearShort"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dayLong",
                    "type": ForwardRef("CtR2.DayLong"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "monthLong",
                    "type": ForwardRef("CtR2.MonthLong"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "yearLong",
                    "type": ForwardRef("CtR2.YearLong"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "annotationRef",
                    "type": ForwardRef("CtR2.AnnotationRef"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "footnoteRef",
                    "type": ForwardRef("CtR2.FootnoteRef"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "endnoteRef",
                    "type": ForwardRef("CtR2.EndnoteRef"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "separator",
                    "type": ForwardRef("CtR2.Separator"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "continuationSeparator",
                    "type": ForwardRef("CtR2.ContinuationSeparator"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sym",
                    "type": CtSym,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "pgNum",
                    "type": ForwardRef("CtR2.PgNum"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cr",
                    "type": ForwardRef("CtR2.Cr"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tab",
                    "type": ForwardRef("CtR2.Tab"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "object",
                    "type": CtObject,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "pict",
                    "type": CtPicture4,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "fldChar",
                    "type": CtFldChar,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ruby",
                    "type": ForwardRef("CtRuby"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "footnoteReference",
                    "type": ForwardRef("CtR2.FootnoteReference"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "endnoteReference",
                    "type": ForwardRef("CtR2.EndnoteReference"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentReference",
                    "type": CtMarkup,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "drawing",
                    "type": CtDrawing3,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ptab",
                    "type": CtPtab,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "lastRenderedPageBreak",
                    "type": ForwardRef("CtR2.LastRenderedPageBreak"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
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

    @dataclass(kw_only=True)
    class T(CtText2):
        pass

    @dataclass(kw_only=True)
    class DelText(CtText2):
        pass

    @dataclass(kw_only=True)
    class InstrText(CtText2):
        pass

    @dataclass(kw_only=True)
    class DelInstrText(CtText2):
        pass

    @dataclass(kw_only=True)
    class NoBreakHyphen(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class SoftHyphen(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class DayShort(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class MonthShort(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class YearShort(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class DayLong(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class MonthLong(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class YearLong(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class AnnotationRef(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class FootnoteRef(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class EndnoteRef(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Separator(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class ContinuationSeparator(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class PgNum(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Cr(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Tab(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class FootnoteReference(CtFtnEdnRef):
        pass

    @dataclass(kw_only=True)
    class EndnoteReference(CtFtnEdnRef):
        pass

    @dataclass(kw_only=True)
    class LastRenderedPageBreak(CtEmpty1):
        pass


@dataclass(kw_only=True)
class OMathPara(CtOmathPara):
    class Meta:
        name = "oMathPara"
        namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )


@dataclass(kw_only=True)
class CtRunTrackChange(CtTrackChange):
    class Meta:
        name = "CT_RunTrackChange"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtRunTrackChange.BookmarkEnd
        | CtRunTrackChange.MoveFromRangeStart
        | CtRunTrackChange.MoveFromRangeEnd
        | CtRunTrackChange.MoveToRangeStart
        | CtRunTrackChange.MoveToRangeEnd
        | CtRunTrackChange.CommentRangeStart
        | CtRunTrackChange.CommentRangeEnd
        | CtRunTrackChange.CustomXmlInsRangeStart
        | CtRunTrackChange.CustomXmlInsRangeEnd
        | CtRunTrackChange.CustomXmlDelRangeStart
        | CtRunTrackChange.CustomXmlDelRangeEnd
        | CtRunTrackChange.CustomXmlMoveFromRangeStart
        | CtRunTrackChange.CustomXmlMoveFromRangeEnd
        | CtRunTrackChange.CustomXmlMoveToRangeStart
        | CtRunTrackChange.CustomXmlMoveToRangeEnd
        | Ins
        | Del
        | MoveFrom
        | MoveTo
        | OMathPara
        | OMath
        | CtAcc
        | CtBar
        | CtBox
        | CtBorderBox
        | CtD
        | CtEqArr
        | CtF1
        | CtFunc
        | CtGroupChr
        | CtLimLow
        | CtLimUpp
        | CtM
        | CtNary
        | CtPhant
        | CtRad
        | CtSpre
        | CtSsub
        | CtSsubSup
        | CtSsup
        | CtR1
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": ForwardRef("CtDirContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": ForwardRef("CtBdoContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": ForwardRef("CtR2"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtRunTrackChange.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtRunTrackChange.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtRunTrackChange.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtRunTrackChange.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtRunTrackChange.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtRunTrackChange.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtRunTrackChange.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlInsRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlDelRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtRunTrackChange.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": ForwardRef("OMathPara"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": ForwardRef("OMath"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "acc",
                    "type": CtAcc,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "bar",
                    "type": CtBar,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "box",
                    "type": CtBox,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "borderBox",
                    "type": CtBorderBox,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "d",
                    "type": CtD,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "eqArr",
                    "type": CtEqArr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "f",
                    "type": CtF1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "func",
                    "type": CtFunc,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "groupChr",
                    "type": CtGroupChr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "limLow",
                    "type": CtLimLow,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "limUpp",
                    "type": CtLimUpp,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "m",
                    "type": CtM,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "nary",
                    "type": CtNary,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "phant",
                    "type": CtPhant,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "rad",
                    "type": CtRad,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sPre",
                    "type": CtSpre,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSub",
                    "type": CtSsub,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSubSup",
                    "type": CtSsubSup,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSup",
                    "type": CtSsup,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "r",
                    "type": CtR1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass


@dataclass(kw_only=True)
class CtOmath:
    class Meta:
        name = "CT_OMath"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    choice: list[
        CtAcc
        | CtBar
        | CtBox
        | CtBorderBox
        | CtD
        | CtEqArr
        | CtF1
        | CtFunc
        | CtGroupChr
        | CtLimLow
        | CtLimUpp
        | CtM
        | CtNary
        | CtPhant
        | CtRad
        | CtSpre
        | CtSsub
        | CtSsubSup
        | CtSsup
        | CtR1
        | CtCustomXmlRun
        | CtSimpleField
        | CtHyperlink2
        | CtSmartTagRun
        | CtSdtRun
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtOmath.BookmarkEnd
        | CtOmath.MoveFromRangeStart
        | CtOmath.MoveFromRangeEnd
        | CtOmath.MoveToRangeStart
        | CtOmath.MoveToRangeEnd
        | CtOmath.CommentRangeStart
        | CtOmath.CommentRangeEnd
        | CtOmath.CustomXmlInsRangeStart
        | CtOmath.CustomXmlInsRangeEnd
        | CtOmath.CustomXmlDelRangeStart
        | CtOmath.CustomXmlDelRangeEnd
        | CtOmath.CustomXmlMoveFromRangeStart
        | CtOmath.CustomXmlMoveFromRangeEnd
        | CtOmath.CustomXmlMoveToRangeStart
        | CtOmath.CustomXmlMoveToRangeEnd
        | CtOmath.Ins
        | CtOmath.Del
        | CtOmath.MoveFrom
        | CtOmath.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "acc",
                    "type": CtAcc,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "bar",
                    "type": CtBar,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "box",
                    "type": CtBox,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "borderBox",
                    "type": CtBorderBox,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "d",
                    "type": CtD,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "eqArr",
                    "type": CtEqArr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "f",
                    "type": CtF1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "func",
                    "type": CtFunc,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "groupChr",
                    "type": CtGroupChr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "limLow",
                    "type": CtLimLow,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "limUpp",
                    "type": CtLimUpp,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "m",
                    "type": CtM,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "nary",
                    "type": CtNary,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "phant",
                    "type": CtPhant,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "rad",
                    "type": CtRad,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sPre",
                    "type": CtSpre,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSub",
                    "type": CtSsub,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSubSup",
                    "type": CtSsubSup,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSup",
                    "type": CtSsup,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "r",
                    "type": CtR1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "fldSimple",
                    "type": ForwardRef("CtSimpleField"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": ForwardRef("CtHyperlink2"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtOmath.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtOmath.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtOmath.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtOmath.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtOmath.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtOmath.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtOmath.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtOmath.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtOmath.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtOmath.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtOmath.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef("CtOmath.CustomXmlMoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef("CtOmath.CustomXmlMoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef("CtOmath.CustomXmlMoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtOmath.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtOmath.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtOmath.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtOmath.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtOmath.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": ForwardRef("OMath"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class Del(CtRunTrackChange):
    class Meta:
        global_type = False


@dataclass(kw_only=True)
class Ins(CtRunTrackChange):
    class Meta:
        global_type = False


@dataclass(kw_only=True)
class MoveFrom(CtRunTrackChange):
    class Meta:
        global_type = False


@dataclass(kw_only=True)
class MoveTo(CtRunTrackChange):
    class Meta:
        global_type = False


@dataclass(kw_only=True)
class OMath(CtOmath):
    class Meta:
        name = "oMath"
        namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )


@dataclass(kw_only=True)
class CtRubyContent:
    class Meta:
        name = "CT_RubyContent"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    choice: list[
        CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtRubyContent.BookmarkEnd
        | CtRubyContent.MoveFromRangeStart
        | CtRubyContent.MoveFromRangeEnd
        | CtRubyContent.MoveToRangeStart
        | CtRubyContent.MoveToRangeEnd
        | CtRubyContent.CommentRangeStart
        | CtRubyContent.CommentRangeEnd
        | CtRubyContent.CustomXmlInsRangeStart
        | CtRubyContent.CustomXmlInsRangeEnd
        | CtRubyContent.CustomXmlDelRangeStart
        | CtRubyContent.CustomXmlDelRangeEnd
        | CtRubyContent.CustomXmlMoveFromRangeStart
        | CtRubyContent.CustomXmlMoveFromRangeEnd
        | CtRubyContent.CustomXmlMoveToRangeStart
        | CtRubyContent.CustomXmlMoveToRangeEnd
        | CtRubyContent.Ins
        | CtRubyContent.Del
        | CtRubyContent.MoveFrom
        | CtRubyContent.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtRubyContent.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtRubyContent.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtRubyContent.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtRubyContent.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtRubyContent.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtRubyContent.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtRubyContent.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtRubyContent.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtRubyContent.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtRubyContent.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtRubyContent.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtRubyContent.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtRubyContent.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtRubyContent.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtRubyContent.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtRubyContent.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtRubyContent.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtRubyContent.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtRubyContent.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtSimpleField:
    class Meta:
        name = "CT_SimpleField"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    fld_data: CtText2 | None = field(
        default=None,
        metadata={
            "name": "fldData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtSimpleField.BookmarkEnd
        | CtSimpleField.MoveFromRangeStart
        | CtSimpleField.MoveFromRangeEnd
        | CtSimpleField.MoveToRangeStart
        | CtSimpleField.MoveToRangeEnd
        | CtSimpleField.CommentRangeStart
        | CtSimpleField.CommentRangeEnd
        | CtSimpleField.CustomXmlInsRangeStart
        | CtSimpleField.CustomXmlInsRangeEnd
        | CtSimpleField.CustomXmlDelRangeStart
        | CtSimpleField.CustomXmlDelRangeEnd
        | CtSimpleField.CustomXmlMoveFromRangeStart
        | CtSimpleField.CustomXmlMoveFromRangeEnd
        | CtSimpleField.CustomXmlMoveToRangeStart
        | CtSimpleField.CustomXmlMoveToRangeEnd
        | CtSimpleField.Ins
        | CtSimpleField.Del
        | CtSimpleField.MoveFrom
        | CtSimpleField.MoveTo
        | OMathPara
        | OMath
        | CtSimpleField
        | CtHyperlink2
        | CtRel2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": ForwardRef("CtDirContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": ForwardRef("CtBdoContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtSimpleField.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtSimpleField.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtSimpleField.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtSimpleField.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtSimpleField.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtSimpleField.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtSimpleField.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtSimpleField.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtSimpleField.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtSimpleField.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtSimpleField.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtSimpleField.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtSimpleField.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtSimpleField.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtSimpleField.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtSimpleField.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtSimpleField.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtSimpleField.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtSimpleField.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "fldSimple",
                    "type": ForwardRef("CtSimpleField"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": ForwardRef("CtHyperlink2"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "subDoc",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    instr: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    fld_lock: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "fldLock",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    dirty: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtHyperlink2:
    class Meta:
        name = "CT_Hyperlink"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtHyperlink2.BookmarkEnd
        | CtHyperlink2.MoveFromRangeStart
        | CtHyperlink2.MoveFromRangeEnd
        | CtHyperlink2.MoveToRangeStart
        | CtHyperlink2.MoveToRangeEnd
        | CtHyperlink2.CommentRangeStart
        | CtHyperlink2.CommentRangeEnd
        | CtHyperlink2.CustomXmlInsRangeStart
        | CtHyperlink2.CustomXmlInsRangeEnd
        | CtHyperlink2.CustomXmlDelRangeStart
        | CtHyperlink2.CustomXmlDelRangeEnd
        | CtHyperlink2.CustomXmlMoveFromRangeStart
        | CtHyperlink2.CustomXmlMoveFromRangeEnd
        | CtHyperlink2.CustomXmlMoveToRangeStart
        | CtHyperlink2.CustomXmlMoveToRangeEnd
        | CtHyperlink2.Ins
        | CtHyperlink2.Del
        | CtHyperlink2.MoveFrom
        | CtHyperlink2.MoveTo
        | OMathPara
        | OMath
        | CtSimpleField
        | CtHyperlink2
        | CtRel2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": ForwardRef("CtDirContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": ForwardRef("CtBdoContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtHyperlink2.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtHyperlink2.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtHyperlink2.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtHyperlink2.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtHyperlink2.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtHyperlink2.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtHyperlink2.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtHyperlink2.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtHyperlink2.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtHyperlink2.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtHyperlink2.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtHyperlink2.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtHyperlink2.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtHyperlink2.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtHyperlink2.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtHyperlink2.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtHyperlink2.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtHyperlink2.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtHyperlink2.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "fldSimple",
                    "type": CtSimpleField,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": ForwardRef("CtHyperlink2"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "subDoc",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    tgt_frame: str | None = field(
        default=None,
        metadata={
            "name": "tgtFrame",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tooltip: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    doc_location: str | None = field(
        default=None,
        metadata={
            "name": "docLocation",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    history: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    anchor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtRuby:
    class Meta:
        name = "CT_Ruby"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    ruby_pr: CtRubyPr = field(
        metadata={
            "name": "rubyPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    rt: CtRubyContent = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    ruby_base: CtRubyContent = field(
        metadata={
            "name": "rubyBase",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )


@dataclass(kw_only=True)
class CtDirContentRun:
    class Meta:
        name = "CT_DirContentRun"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtDirContentRun.BookmarkEnd
        | CtDirContentRun.MoveFromRangeStart
        | CtDirContentRun.MoveFromRangeEnd
        | CtDirContentRun.MoveToRangeStart
        | CtDirContentRun.MoveToRangeEnd
        | CtDirContentRun.CommentRangeStart
        | CtDirContentRun.CommentRangeEnd
        | CtDirContentRun.CustomXmlInsRangeStart
        | CtDirContentRun.CustomXmlInsRangeEnd
        | CtDirContentRun.CustomXmlDelRangeStart
        | CtDirContentRun.CustomXmlDelRangeEnd
        | CtDirContentRun.CustomXmlMoveFromRangeStart
        | CtDirContentRun.CustomXmlMoveFromRangeEnd
        | CtDirContentRun.CustomXmlMoveToRangeStart
        | CtDirContentRun.CustomXmlMoveToRangeEnd
        | CtDirContentRun.Ins
        | CtDirContentRun.Del
        | CtDirContentRun.MoveFrom
        | CtDirContentRun.MoveTo
        | OMathPara
        | OMath
        | CtSimpleField
        | CtHyperlink2
        | CtRel2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": ForwardRef("CtDirContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": ForwardRef("CtBdoContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtDirContentRun.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtDirContentRun.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtDirContentRun.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtDirContentRun.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtDirContentRun.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtDirContentRun.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtDirContentRun.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtDirContentRun.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtDirContentRun.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtDirContentRun.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtDirContentRun.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtDirContentRun.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtDirContentRun.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtDirContentRun.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtDirContentRun.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtDirContentRun.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtDirContentRun.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtDirContentRun.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtDirContentRun.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "fldSimple",
                    "type": CtSimpleField,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": CtHyperlink2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "subDoc",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    val: StDirection2 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtBdoContentRun:
    class Meta:
        name = "CT_BdoContentRun"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtBdoContentRun.BookmarkEnd
        | CtBdoContentRun.MoveFromRangeStart
        | CtBdoContentRun.MoveFromRangeEnd
        | CtBdoContentRun.MoveToRangeStart
        | CtBdoContentRun.MoveToRangeEnd
        | CtBdoContentRun.CommentRangeStart
        | CtBdoContentRun.CommentRangeEnd
        | CtBdoContentRun.CustomXmlInsRangeStart
        | CtBdoContentRun.CustomXmlInsRangeEnd
        | CtBdoContentRun.CustomXmlDelRangeStart
        | CtBdoContentRun.CustomXmlDelRangeEnd
        | CtBdoContentRun.CustomXmlMoveFromRangeStart
        | CtBdoContentRun.CustomXmlMoveFromRangeEnd
        | CtBdoContentRun.CustomXmlMoveToRangeStart
        | CtBdoContentRun.CustomXmlMoveToRangeEnd
        | CtBdoContentRun.Ins
        | CtBdoContentRun.Del
        | CtBdoContentRun.MoveFrom
        | CtBdoContentRun.MoveTo
        | OMathPara
        | OMath
        | CtSimpleField
        | CtHyperlink2
        | CtRel2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": CtDirContentRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": ForwardRef("CtBdoContentRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtBdoContentRun.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtBdoContentRun.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtBdoContentRun.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtBdoContentRun.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtBdoContentRun.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtBdoContentRun.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtBdoContentRun.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtBdoContentRun.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtBdoContentRun.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtBdoContentRun.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtBdoContentRun.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtBdoContentRun.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtBdoContentRun.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtBdoContentRun.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtBdoContentRun.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtBdoContentRun.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtBdoContentRun.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtBdoContentRun.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtBdoContentRun.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "fldSimple",
                    "type": CtSimpleField,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": CtHyperlink2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "subDoc",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    val: StDirection2 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtSdtContentRun:
    class Meta:
        name = "CT_SdtContentRun"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtSdtContentRun.BookmarkEnd
        | CtSdtContentRun.MoveFromRangeStart
        | CtSdtContentRun.MoveFromRangeEnd
        | CtSdtContentRun.MoveToRangeStart
        | CtSdtContentRun.MoveToRangeEnd
        | CtSdtContentRun.CommentRangeStart
        | CtSdtContentRun.CommentRangeEnd
        | CtSdtContentRun.CustomXmlInsRangeStart
        | CtSdtContentRun.CustomXmlInsRangeEnd
        | CtSdtContentRun.CustomXmlDelRangeStart
        | CtSdtContentRun.CustomXmlDelRangeEnd
        | CtSdtContentRun.CustomXmlMoveFromRangeStart
        | CtSdtContentRun.CustomXmlMoveFromRangeEnd
        | CtSdtContentRun.CustomXmlMoveToRangeStart
        | CtSdtContentRun.CustomXmlMoveToRangeEnd
        | CtSdtContentRun.Ins
        | CtSdtContentRun.Del
        | CtSdtContentRun.MoveFrom
        | CtSdtContentRun.MoveTo
        | OMathPara
        | OMath
        | CtSimpleField
        | CtHyperlink2
        | CtRel2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": CtDirContentRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": CtBdoContentRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtSdtContentRun.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtSdtContentRun.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtSdtContentRun.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtSdtContentRun.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtSdtContentRun.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtSdtContentRun.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtSdtContentRun.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRun.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtSdtContentRun.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRun.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtSdtContentRun.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRun.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentRun.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRun.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentRun.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtSdtContentRun.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtSdtContentRun.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtSdtContentRun.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtSdtContentRun.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "fldSimple",
                    "type": CtSimpleField,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": CtHyperlink2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "subDoc",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtSdtRun:
    class Meta:
        name = "CT_SdtRun"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    sdt_pr: CtSdtPr | None = field(
        default=None,
        metadata={
            "name": "sdtPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    sdt_end_pr: CtSdtEndPr | None = field(
        default=None,
        metadata={
            "name": "sdtEndPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    sdt_content: CtSdtContentRun | None = field(
        default=None,
        metadata={
            "name": "sdtContent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )


@dataclass(kw_only=True)
class CtCustomXmlRun:
    class Meta:
        name = "CT_CustomXmlRun"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    custom_xml_pr: CtCustomXmlPr | None = field(
        default=None,
        metadata={
            "name": "customXmlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtCustomXmlRun.BookmarkEnd
        | CtCustomXmlRun.MoveFromRangeStart
        | CtCustomXmlRun.MoveFromRangeEnd
        | CtCustomXmlRun.MoveToRangeStart
        | CtCustomXmlRun.MoveToRangeEnd
        | CtCustomXmlRun.CommentRangeStart
        | CtCustomXmlRun.CommentRangeEnd
        | CtCustomXmlRun.CustomXmlInsRangeStart
        | CtCustomXmlRun.CustomXmlInsRangeEnd
        | CtCustomXmlRun.CustomXmlDelRangeStart
        | CtCustomXmlRun.CustomXmlDelRangeEnd
        | CtCustomXmlRun.CustomXmlMoveFromRangeStart
        | CtCustomXmlRun.CustomXmlMoveFromRangeEnd
        | CtCustomXmlRun.CustomXmlMoveToRangeStart
        | CtCustomXmlRun.CustomXmlMoveToRangeEnd
        | CtCustomXmlRun.Ins
        | CtCustomXmlRun.Del
        | CtCustomXmlRun.MoveFrom
        | CtCustomXmlRun.MoveTo
        | OMathPara
        | OMath
        | CtSimpleField
        | CtHyperlink2
        | CtRel2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": CtDirContentRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": CtBdoContentRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtCustomXmlRun.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtCustomXmlRun.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtCustomXmlRun.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtCustomXmlRun.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtCustomXmlRun.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtCustomXmlRun.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtCustomXmlRun.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRun.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtCustomXmlRun.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRun.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtCustomXmlRun.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRun.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlRun.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRun.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlRun.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtCustomXmlRun.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtCustomXmlRun.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtCustomXmlRun.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtCustomXmlRun.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "fldSimple",
                    "type": CtSimpleField,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": CtHyperlink2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "subDoc",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    uri: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    element: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_length": 1,
            "max_length": 255,
        }
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtSmartTagRun:
    class Meta:
        name = "CT_SmartTagRun"
        target_namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

    smart_tag_pr: CtSmartTagPr1 | None = field(
        default=None,
        metadata={
            "name": "smartTagPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtCustomXmlRun
        | CtSmartTagRun
        | CtSdtRun
        | CtDirContentRun
        | CtBdoContentRun
        | CtR2
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtSmartTagRun.BookmarkEnd
        | CtSmartTagRun.MoveFromRangeStart
        | CtSmartTagRun.MoveFromRangeEnd
        | CtSmartTagRun.MoveToRangeStart
        | CtSmartTagRun.MoveToRangeEnd
        | CtSmartTagRun.CommentRangeStart
        | CtSmartTagRun.CommentRangeEnd
        | CtSmartTagRun.CustomXmlInsRangeStart
        | CtSmartTagRun.CustomXmlInsRangeEnd
        | CtSmartTagRun.CustomXmlDelRangeStart
        | CtSmartTagRun.CustomXmlDelRangeEnd
        | CtSmartTagRun.CustomXmlMoveFromRangeStart
        | CtSmartTagRun.CustomXmlMoveFromRangeEnd
        | CtSmartTagRun.CustomXmlMoveToRangeStart
        | CtSmartTagRun.CustomXmlMoveToRangeEnd
        | CtSmartTagRun.Ins
        | CtSmartTagRun.Del
        | CtSmartTagRun.MoveFrom
        | CtSmartTagRun.MoveTo
        | OMathPara
        | OMath
        | CtSimpleField
        | CtHyperlink2
        | CtRel2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": CtCustomXmlRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": ForwardRef("CtSmartTagRun"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dir",
                    "type": CtDirContentRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdo",
                    "type": CtBdoContentRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "r",
                    "type": CtR2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtSmartTagRun.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtSmartTagRun.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtSmartTagRun.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtSmartTagRun.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtSmartTagRun.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtSmartTagRun.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtSmartTagRun.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtSmartTagRun.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtSmartTagRun.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtSmartTagRun.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtSmartTagRun.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtSmartTagRun.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtSmartTagRun.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtSmartTagRun.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtSmartTagRun.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtSmartTagRun.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtSmartTagRun.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtSmartTagRun.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtSmartTagRun.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "fldSimple",
                    "type": CtSimpleField,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": CtHyperlink2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "subDoc",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    uri: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    element: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_length": 1,
            "max_length": 255,
        }
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass


@dataclass(kw_only=True)
class CtOmathArg:
    class Meta:
        name = "CT_OMathArg"
        target_namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/math"
        )

    arg_pr: CtOmathArgPr | None = field(
        default=None,
        metadata={
            "name": "argPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    choice: list[
        CtAcc
        | CtBar
        | CtBox
        | CtBorderBox
        | CtD
        | CtEqArr
        | CtF1
        | CtFunc
        | CtGroupChr
        | CtLimLow
        | CtLimUpp
        | CtM
        | CtNary
        | CtPhant
        | CtRad
        | CtSpre
        | CtSsub
        | CtSsubSup
        | CtSsup
        | CtR1
        | CtCustomXmlRun
        | CtSimpleField
        | CtHyperlink2
        | CtSmartTagRun
        | CtSdtRun
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtOmathArg.BookmarkEnd
        | CtOmathArg.MoveFromRangeStart
        | CtOmathArg.MoveFromRangeEnd
        | CtOmathArg.MoveToRangeStart
        | CtOmathArg.MoveToRangeEnd
        | CtOmathArg.CommentRangeStart
        | CtOmathArg.CommentRangeEnd
        | CtOmathArg.CustomXmlInsRangeStart
        | CtOmathArg.CustomXmlInsRangeEnd
        | CtOmathArg.CustomXmlDelRangeStart
        | CtOmathArg.CustomXmlDelRangeEnd
        | CtOmathArg.CustomXmlMoveFromRangeStart
        | CtOmathArg.CustomXmlMoveFromRangeEnd
        | CtOmathArg.CustomXmlMoveToRangeStart
        | CtOmathArg.CustomXmlMoveToRangeEnd
        | CtOmathArg.Ins
        | CtOmathArg.Del
        | CtOmathArg.MoveFrom
        | CtOmathArg.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "acc",
                    "type": CtAcc,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "bar",
                    "type": CtBar,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "box",
                    "type": CtBox,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "borderBox",
                    "type": CtBorderBox,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "d",
                    "type": CtD,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "eqArr",
                    "type": CtEqArr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "f",
                    "type": CtF1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "func",
                    "type": CtFunc,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "groupChr",
                    "type": CtGroupChr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "limLow",
                    "type": CtLimLow,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "limUpp",
                    "type": CtLimUpp,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "m",
                    "type": CtM,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "nary",
                    "type": CtNary,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "phant",
                    "type": CtPhant,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "rad",
                    "type": CtRad,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sPre",
                    "type": CtSpre,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSub",
                    "type": CtSsub,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSubSup",
                    "type": CtSsubSup,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sSup",
                    "type": CtSsup,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "r",
                    "type": CtR1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "customXml",
                    "type": CtCustomXmlRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "fldSimple",
                    "type": CtSimpleField,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "hyperlink",
                    "type": CtHyperlink2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smartTag",
                    "type": CtSmartTagRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "proofErr",
                    "type": CtProofErr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permStart",
                    "type": CtPermStart,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "permEnd",
                    "type": CtPerm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtOmathArg.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtOmathArg.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtOmathArg.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtOmathArg.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtOmathArg.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtOmathArg.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtOmathArg.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtOmathArg.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtOmathArg.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtOmathArg.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtOmathArg.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtOmathArg.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef("CtOmathArg.CustomXmlMoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef("CtOmathArg.CustomXmlMoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtOmathArg.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtOmathArg.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtOmathArg.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtOmathArg.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtOmathArg.MoveTo"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMathPara",
                    "type": OMathPara,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "oMath",
                    "type": OMath,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
            ),
        },
    )
    ctrl_pr: CtCtrlPr | None = field(
        default=None,
        metadata={
            "name": "ctrlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )

    @dataclass(kw_only=True)
    class BookmarkEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveFromRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeStart(CtMoveBookmark):
        pass

    @dataclass(kw_only=True)
    class MoveToRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeStart(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CommentRangeEnd(CtMarkupRange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlInsRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlDelRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveFromRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeStart(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CustomXmlMoveToRangeEnd(CtMarkup):
        pass

    @dataclass(kw_only=True)
    class Ins(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class Del(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveFrom(CtRunTrackChange):
        pass

    @dataclass(kw_only=True)
    class MoveTo(CtRunTrackChange):
        pass
