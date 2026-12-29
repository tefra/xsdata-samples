from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_acc import (
    CtRunTrackChange,
    OMath,
    OMathPara,
)
from ooxml.models.ct_alt_chunk import CtAltChunk
from ooxml.models.ct_bookmark import CtBookmark
from ooxml.models.ct_custom_xml_pr import CtCustomXmlPr
from ooxml.models.ct_markup import CtMarkup
from ooxml.models.ct_markup_range import CtMarkupRange
from ooxml.models.ct_move_bookmark import CtMoveBookmark
from ooxml.models.ct_p import CtP
from ooxml.models.ct_perm import CtPerm
from ooxml.models.ct_perm_start import CtPermStart
from ooxml.models.ct_proof_err import CtProofErr
from ooxml.models.ct_sdt_end_pr import CtSdtEndPr
from ooxml.models.ct_sdt_pr import CtSdtPr
from ooxml.models.ct_tbl_grid import CtTblGrid
from ooxml.models.ct_tbl_pr import CtTblPr
from ooxml.models.ct_tbl_pr_ex import CtTblPrEx
from ooxml.models.ct_tc_pr import CtTcPr
from ooxml.models.ct_tr_pr import CtTrPr
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSdtContentBlock:
    class Meta:
        name = "CT_SdtContentBlock"

    choice: list[
        CtCustomXmlBlock
        | CtSdtBlock
        | CtP
        | CtTbl
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtSdtContentBlock.BookmarkEnd
        | CtSdtContentBlock.MoveFromRangeStart
        | CtSdtContentBlock.MoveFromRangeEnd
        | CtSdtContentBlock.MoveToRangeStart
        | CtSdtContentBlock.MoveToRangeEnd
        | CtSdtContentBlock.CommentRangeStart
        | CtSdtContentBlock.CommentRangeEnd
        | CtSdtContentBlock.CustomXmlInsRangeStart
        | CtSdtContentBlock.CustomXmlInsRangeEnd
        | CtSdtContentBlock.CustomXmlDelRangeStart
        | CtSdtContentBlock.CustomXmlDelRangeEnd
        | CtSdtContentBlock.CustomXmlMoveFromRangeStart
        | CtSdtContentBlock.CustomXmlMoveFromRangeEnd
        | CtSdtContentBlock.CustomXmlMoveToRangeStart
        | CtSdtContentBlock.CustomXmlMoveToRangeEnd
        | CtSdtContentBlock.Ins
        | CtSdtContentBlock.Del
        | CtSdtContentBlock.MoveFrom
        | CtSdtContentBlock.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlBlock"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtBlock"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "p",
                    "type": CtP,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tbl",
                    "type": ForwardRef("CtTbl"),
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
                    "type": ForwardRef("CtSdtContentBlock.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtSdtContentBlock.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtSdtContentBlock.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtSdtContentBlock.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtSdtContentBlock.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtSdtContentBlock.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtSdtContentBlock.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlInsRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlDelRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentBlock.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtSdtContentBlock.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtSdtContentBlock.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtSdtContentBlock.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtSdtContentBlock.MoveTo"),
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
class CtSdtContentCell:
    class Meta:
        name = "CT_SdtContentCell"

    choice: list[
        CtTc
        | CtCustomXmlCell
        | CtSdtCell
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtSdtContentCell.BookmarkEnd
        | CtSdtContentCell.MoveFromRangeStart
        | CtSdtContentCell.MoveFromRangeEnd
        | CtSdtContentCell.MoveToRangeStart
        | CtSdtContentCell.MoveToRangeEnd
        | CtSdtContentCell.CommentRangeStart
        | CtSdtContentCell.CommentRangeEnd
        | CtSdtContentCell.CustomXmlInsRangeStart
        | CtSdtContentCell.CustomXmlInsRangeEnd
        | CtSdtContentCell.CustomXmlDelRangeStart
        | CtSdtContentCell.CustomXmlDelRangeEnd
        | CtSdtContentCell.CustomXmlMoveFromRangeStart
        | CtSdtContentCell.CustomXmlMoveFromRangeEnd
        | CtSdtContentCell.CustomXmlMoveToRangeStart
        | CtSdtContentCell.CustomXmlMoveToRangeEnd
        | CtSdtContentCell.Ins
        | CtSdtContentCell.Del
        | CtSdtContentCell.MoveFrom
        | CtSdtContentCell.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tc",
                    "type": ForwardRef("CtTc"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlCell"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtCell"),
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
                    "type": ForwardRef("CtSdtContentCell.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtSdtContentCell.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtSdtContentCell.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtSdtContentCell.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtSdtContentCell.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtSdtContentCell.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtSdtContentCell.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlInsRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlDelRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentCell.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtSdtContentCell.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtSdtContentCell.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtSdtContentCell.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtSdtContentCell.MoveTo"),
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
class CtSdtContentRow:
    class Meta:
        name = "CT_SdtContentRow"

    choice: list[
        CtRow1
        | CtCustomXmlRow
        | CtSdtRow
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtSdtContentRow.BookmarkEnd
        | CtSdtContentRow.MoveFromRangeStart
        | CtSdtContentRow.MoveFromRangeEnd
        | CtSdtContentRow.MoveToRangeStart
        | CtSdtContentRow.MoveToRangeEnd
        | CtSdtContentRow.CommentRangeStart
        | CtSdtContentRow.CommentRangeEnd
        | CtSdtContentRow.CustomXmlInsRangeStart
        | CtSdtContentRow.CustomXmlInsRangeEnd
        | CtSdtContentRow.CustomXmlDelRangeStart
        | CtSdtContentRow.CustomXmlDelRangeEnd
        | CtSdtContentRow.CustomXmlMoveFromRangeStart
        | CtSdtContentRow.CustomXmlMoveFromRangeEnd
        | CtSdtContentRow.CustomXmlMoveToRangeStart
        | CtSdtContentRow.CustomXmlMoveToRangeEnd
        | CtSdtContentRow.Ins
        | CtSdtContentRow.Del
        | CtSdtContentRow.MoveFrom
        | CtSdtContentRow.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tr",
                    "type": ForwardRef("CtRow1"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRow"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": ForwardRef("CtSdtRow"),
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
                    "type": ForwardRef("CtSdtContentRow.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtSdtContentRow.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtSdtContentRow.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtSdtContentRow.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtSdtContentRow.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtSdtContentRow.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtSdtContentRow.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRow.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtSdtContentRow.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRow.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtSdtContentRow.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRow.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentRow.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtSdtContentRow.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtSdtContentRow.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtSdtContentRow.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtSdtContentRow.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtSdtContentRow.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtSdtContentRow.MoveTo"),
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
class CtSdtBlock:
    class Meta:
        name = "CT_SdtBlock"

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
    sdt_content: CtSdtContentBlock | None = field(
        default=None,
        metadata={
            "name": "sdtContent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )


@dataclass(kw_only=True)
class CtSdtCell:
    class Meta:
        name = "CT_SdtCell"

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
    sdt_content: CtSdtContentCell | None = field(
        default=None,
        metadata={
            "name": "sdtContent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )


@dataclass(kw_only=True)
class CtSdtRow:
    class Meta:
        name = "CT_SdtRow"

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
    sdt_content: CtSdtContentRow | None = field(
        default=None,
        metadata={
            "name": "sdtContent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )


@dataclass(kw_only=True)
class CtCustomXmlBlock:
    class Meta:
        name = "CT_CustomXmlBlock"

    custom_xml_pr: CtCustomXmlPr | None = field(
        default=None,
        metadata={
            "name": "customXmlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtCustomXmlBlock
        | CtSdtBlock
        | CtP
        | CtTbl
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtCustomXmlBlock.BookmarkEnd
        | CtCustomXmlBlock.MoveFromRangeStart
        | CtCustomXmlBlock.MoveFromRangeEnd
        | CtCustomXmlBlock.MoveToRangeStart
        | CtCustomXmlBlock.MoveToRangeEnd
        | CtCustomXmlBlock.CommentRangeStart
        | CtCustomXmlBlock.CommentRangeEnd
        | CtCustomXmlBlock.CustomXmlInsRangeStart
        | CtCustomXmlBlock.CustomXmlInsRangeEnd
        | CtCustomXmlBlock.CustomXmlDelRangeStart
        | CtCustomXmlBlock.CustomXmlDelRangeEnd
        | CtCustomXmlBlock.CustomXmlMoveFromRangeStart
        | CtCustomXmlBlock.CustomXmlMoveFromRangeEnd
        | CtCustomXmlBlock.CustomXmlMoveToRangeStart
        | CtCustomXmlBlock.CustomXmlMoveToRangeEnd
        | CtCustomXmlBlock.Ins
        | CtCustomXmlBlock.Del
        | CtCustomXmlBlock.MoveFrom
        | CtCustomXmlBlock.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlBlock"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtBlock,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "p",
                    "type": CtP,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tbl",
                    "type": ForwardRef("CtTbl"),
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
                    "type": ForwardRef("CtCustomXmlBlock.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtCustomXmlBlock.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtCustomXmlBlock.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtCustomXmlBlock.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtCustomXmlBlock.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtCustomXmlBlock.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtCustomXmlBlock.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlInsRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlDelRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlBlock.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtCustomXmlBlock.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtCustomXmlBlock.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtCustomXmlBlock.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtCustomXmlBlock.MoveTo"),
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
class CtCustomXmlCell:
    class Meta:
        name = "CT_CustomXmlCell"

    custom_xml_pr: CtCustomXmlPr | None = field(
        default=None,
        metadata={
            "name": "customXmlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtTc
        | CtCustomXmlCell
        | CtSdtCell
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtCustomXmlCell.BookmarkEnd
        | CtCustomXmlCell.MoveFromRangeStart
        | CtCustomXmlCell.MoveFromRangeEnd
        | CtCustomXmlCell.MoveToRangeStart
        | CtCustomXmlCell.MoveToRangeEnd
        | CtCustomXmlCell.CommentRangeStart
        | CtCustomXmlCell.CommentRangeEnd
        | CtCustomXmlCell.CustomXmlInsRangeStart
        | CtCustomXmlCell.CustomXmlInsRangeEnd
        | CtCustomXmlCell.CustomXmlDelRangeStart
        | CtCustomXmlCell.CustomXmlDelRangeEnd
        | CtCustomXmlCell.CustomXmlMoveFromRangeStart
        | CtCustomXmlCell.CustomXmlMoveFromRangeEnd
        | CtCustomXmlCell.CustomXmlMoveToRangeStart
        | CtCustomXmlCell.CustomXmlMoveToRangeEnd
        | CtCustomXmlCell.Ins
        | CtCustomXmlCell.Del
        | CtCustomXmlCell.MoveFrom
        | CtCustomXmlCell.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tc",
                    "type": ForwardRef("CtTc"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlCell"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtCell,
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
                    "type": ForwardRef("CtCustomXmlCell.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtCustomXmlCell.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtCustomXmlCell.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtCustomXmlCell.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtCustomXmlCell.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtCustomXmlCell.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtCustomXmlCell.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlCell.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtCustomXmlCell.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlCell.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtCustomXmlCell.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlCell.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlCell.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlCell.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlCell.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtCustomXmlCell.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtCustomXmlCell.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtCustomXmlCell.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtCustomXmlCell.MoveTo"),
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
class CtCustomXmlRow:
    class Meta:
        name = "CT_CustomXmlRow"

    custom_xml_pr: CtCustomXmlPr | None = field(
        default=None,
        metadata={
            "name": "customXmlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtRow1
        | CtCustomXmlRow
        | CtSdtRow
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtCustomXmlRow.BookmarkEnd
        | CtCustomXmlRow.MoveFromRangeStart
        | CtCustomXmlRow.MoveFromRangeEnd
        | CtCustomXmlRow.MoveToRangeStart
        | CtCustomXmlRow.MoveToRangeEnd
        | CtCustomXmlRow.CommentRangeStart
        | CtCustomXmlRow.CommentRangeEnd
        | CtCustomXmlRow.CustomXmlInsRangeStart
        | CtCustomXmlRow.CustomXmlInsRangeEnd
        | CtCustomXmlRow.CustomXmlDelRangeStart
        | CtCustomXmlRow.CustomXmlDelRangeEnd
        | CtCustomXmlRow.CustomXmlMoveFromRangeStart
        | CtCustomXmlRow.CustomXmlMoveFromRangeEnd
        | CtCustomXmlRow.CustomXmlMoveToRangeStart
        | CtCustomXmlRow.CustomXmlMoveToRangeEnd
        | CtCustomXmlRow.Ins
        | CtCustomXmlRow.Del
        | CtCustomXmlRow.MoveFrom
        | CtCustomXmlRow.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tr",
                    "type": ForwardRef("CtRow1"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXml",
                    "type": ForwardRef("CtCustomXmlRow"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtRow,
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
                    "type": ForwardRef("CtCustomXmlRow.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtCustomXmlRow.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtCustomXmlRow.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtCustomXmlRow.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtCustomXmlRow.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtCustomXmlRow.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtCustomXmlRow.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRow.CustomXmlInsRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtCustomXmlRow.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRow.CustomXmlDelRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtCustomXmlRow.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRow.CustomXmlMoveFromRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlRow.CustomXmlMoveFromRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef(
                        "CtCustomXmlRow.CustomXmlMoveToRangeStart"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef(
                        "CtCustomXmlRow.CustomXmlMoveToRangeEnd"
                    ),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtCustomXmlRow.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtCustomXmlRow.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtCustomXmlRow.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtCustomXmlRow.MoveTo"),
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
class CtTc:
    class Meta:
        name = "CT_Tc"

    tc_pr: CtTcPr | None = field(
        default=None,
        metadata={
            "name": "tcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtCustomXmlBlock
        | CtSdtBlock
        | CtP
        | CtTbl
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtTc.BookmarkEnd
        | CtTc.MoveFromRangeStart
        | CtTc.MoveFromRangeEnd
        | CtTc.MoveToRangeStart
        | CtTc.MoveToRangeEnd
        | CtTc.CommentRangeStart
        | CtTc.CommentRangeEnd
        | CtTc.CustomXmlInsRangeStart
        | CtTc.CustomXmlInsRangeEnd
        | CtTc.CustomXmlDelRangeStart
        | CtTc.CustomXmlDelRangeEnd
        | CtTc.CustomXmlMoveFromRangeStart
        | CtTc.CustomXmlMoveFromRangeEnd
        | CtTc.CustomXmlMoveToRangeStart
        | CtTc.CustomXmlMoveToRangeEnd
        | CtTc.Ins
        | CtTc.Del
        | CtTc.MoveFrom
        | CtTc.MoveTo
        | OMathPara
        | OMath
        | CtAltChunk
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "customXml",
                    "type": CtCustomXmlBlock,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtBlock,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "p",
                    "type": CtP,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tbl",
                    "type": ForwardRef("CtTbl"),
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
                    "type": ForwardRef("CtTc.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtTc.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtTc.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtTc.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtTc.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtTc.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtTc.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtTc.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtTc.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtTc.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtTc.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef("CtTc.CustomXmlMoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef("CtTc.CustomXmlMoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef("CtTc.CustomXmlMoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtTc.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtTc.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtTc.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtTc.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtTc.MoveTo"),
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
                    "name": "altChunk",
                    "type": CtAltChunk,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    id: str | None = field(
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
class CtRow1:
    class Meta:
        name = "CT_Row"

    tbl_pr_ex: CtTblPrEx | None = field(
        default=None,
        metadata={
            "name": "tblPrEx",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tr_pr: CtTrPr | None = field(
        default=None,
        metadata={
            "name": "trPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtTc
        | CtCustomXmlCell
        | CtSdtCell
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtRow1.BookmarkEnd
        | CtRow1.MoveFromRangeStart
        | CtRow1.MoveFromRangeEnd
        | CtRow1.MoveToRangeStart
        | CtRow1.MoveToRangeEnd
        | CtRow1.CommentRangeStart
        | CtRow1.CommentRangeEnd
        | CtRow1.CustomXmlInsRangeStart
        | CtRow1.CustomXmlInsRangeEnd
        | CtRow1.CustomXmlDelRangeStart
        | CtRow1.CustomXmlDelRangeEnd
        | CtRow1.CustomXmlMoveFromRangeStart
        | CtRow1.CustomXmlMoveFromRangeEnd
        | CtRow1.CustomXmlMoveToRangeStart
        | CtRow1.CustomXmlMoveToRangeEnd
        | CtRow1.Ins
        | CtRow1.Del
        | CtRow1.MoveFrom
        | CtRow1.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tc",
                    "type": CtTc,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXml",
                    "type": CtCustomXmlCell,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtCell,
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
                    "type": ForwardRef("CtRow1.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtRow1.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtRow1.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtRow1.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtRow1.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtRow1.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtRow1.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtRow1.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtRow1.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtRow1.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtRow1.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef("CtRow1.CustomXmlMoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef("CtRow1.CustomXmlMoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef("CtRow1.CustomXmlMoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtRow1.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtRow1.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtRow1.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtRow1.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtRow1.MoveTo"),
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
    rsid_tr: bytes | None = field(
        default=None,
        metadata={
            "name": "rsidTr",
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


@dataclass(kw_only=True)
class CtTbl:
    class Meta:
        name = "CT_Tbl"

    choice: list[
        CtBookmark
        | CtTbl.BookmarkEnd
        | CtTbl.MoveFromRangeStart
        | CtTbl.MoveFromRangeEnd
        | CtTbl.MoveToRangeStart
        | CtTbl.MoveToRangeEnd
        | CtTbl.CommentRangeStart
        | CtTbl.CommentRangeEnd
        | CtTbl.CustomXmlInsRangeStart
        | CtTbl.CustomXmlInsRangeEnd
        | CtTbl.CustomXmlDelRangeStart
        | CtTbl.CustomXmlDelRangeEnd
        | CtTbl.CustomXmlMoveFromRangeStart
        | CtTbl.CustomXmlMoveFromRangeEnd
        | CtTbl.CustomXmlMoveToRangeStart
        | CtTbl.CustomXmlMoveToRangeEnd
        | CtTblPr
        | CtTblGrid
        | CtRow1
        | CtCustomXmlRow
        | CtSdtRow
        | CtProofErr
        | CtPermStart
        | CtPerm
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bookmarkStart",
                    "type": CtBookmark,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bookmarkEnd",
                    "type": ForwardRef("CtTbl.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtTbl.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtTbl.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtTbl.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtTbl.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtTbl.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtTbl.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtTbl.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtTbl.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtTbl.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtTbl.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef("CtTbl.CustomXmlMoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef("CtTbl.CustomXmlMoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef("CtTbl.CustomXmlMoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtTbl.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tblPr",
                    "type": CtTblPr,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tblGrid",
                    "type": CtTblGrid,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tr",
                    "type": CtRow1,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXml",
                    "type": CtCustomXmlRow,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sdt",
                    "type": CtSdtRow,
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
            ),
            "min_occurs": 2,
        },
    )
    choice_1: list[
        CtTbl.Ins
        | CtTbl.Del
        | CtTbl.MoveFrom
        | CtTbl.MoveTo
        | OMathPara
        | OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ins",
                    "type": ForwardRef("CtTbl.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtTbl.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtTbl.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtTbl.MoveTo"),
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
