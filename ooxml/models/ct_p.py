from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_acc import (
    CtBdoContentRun,
    CtCustomXmlRun,
    CtDirContentRun,
    CtHyperlink2,
    CtR2,
    CtRunTrackChange,
    CtSdtRun,
    CtSimpleField,
    CtSmartTagRun,
    OMath,
    OMathPara,
)
from ooxml.models.ct_bookmark import CtBookmark
from ooxml.models.ct_markup import CtMarkup
from ooxml.models.ct_markup_range import CtMarkupRange
from ooxml.models.ct_move_bookmark import CtMoveBookmark
from ooxml.models.ct_perm import CtPerm
from ooxml.models.ct_perm_start import CtPermStart
from ooxml.models.ct_ppr import CtPpr
from ooxml.models.ct_proof_err import CtProofErr
from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtP:
    class Meta:
        name = "CT_P"

    p_pr: CtPpr | None = field(
        default=None,
        metadata={
            "name": "pPr",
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
        | CtP.BookmarkEnd
        | CtP.MoveFromRangeStart
        | CtP.MoveFromRangeEnd
        | CtP.MoveToRangeStart
        | CtP.MoveToRangeEnd
        | CtP.CommentRangeStart
        | CtP.CommentRangeEnd
        | CtP.CustomXmlInsRangeStart
        | CtP.CustomXmlInsRangeEnd
        | CtP.CustomXmlDelRangeStart
        | CtP.CustomXmlDelRangeEnd
        | CtP.CustomXmlMoveFromRangeStart
        | CtP.CustomXmlMoveFromRangeEnd
        | CtP.CustomXmlMoveToRangeStart
        | CtP.CustomXmlMoveToRangeEnd
        | CtP.Ins
        | CtP.Del
        | CtP.MoveFrom
        | CtP.MoveTo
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
                    "type": CtSmartTagRun,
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
                    "type": ForwardRef("CtP.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtP.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtP.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtP.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtP.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtP.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtP.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtP.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtP.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtP.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtP.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef("CtP.CustomXmlMoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef("CtP.CustomXmlMoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef("CtP.CustomXmlMoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtP.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtP.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtP.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtP.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtP.MoveTo"),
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
    rsid_p: bytes | None = field(
        default=None,
        metadata={
            "name": "rsidP",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )
    rsid_rdefault: bytes | None = field(
        default=None,
        metadata={
            "name": "rsidRDefault",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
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
