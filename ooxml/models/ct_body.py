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
from ooxml.models.ct_markup import CtMarkup
from ooxml.models.ct_markup_range import CtMarkupRange
from ooxml.models.ct_move_bookmark import CtMoveBookmark
from ooxml.models.ct_p import CtP
from ooxml.models.ct_perm import CtPerm
from ooxml.models.ct_perm_start import CtPermStart
from ooxml.models.ct_proof_err import CtProofErr
from ooxml.models.ct_sdt_content_block import (
    CtCustomXmlBlock,
    CtSdtBlock,
    CtTbl,
)
from ooxml.models.ct_sect_pr import CtSectPr
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtBody:
    class Meta:
        name = "CT_Body"

    choice: list[
        CtCustomXmlBlock
        | CtSdtBlock
        | CtP
        | CtTbl
        | CtProofErr
        | CtPermStart
        | CtPerm
        | CtBookmark
        | CtBody.BookmarkEnd
        | CtBody.MoveFromRangeStart
        | CtBody.MoveFromRangeEnd
        | CtBody.MoveToRangeStart
        | CtBody.MoveToRangeEnd
        | CtBody.CommentRangeStart
        | CtBody.CommentRangeEnd
        | CtBody.CustomXmlInsRangeStart
        | CtBody.CustomXmlInsRangeEnd
        | CtBody.CustomXmlDelRangeStart
        | CtBody.CustomXmlDelRangeEnd
        | CtBody.CustomXmlMoveFromRangeStart
        | CtBody.CustomXmlMoveFromRangeEnd
        | CtBody.CustomXmlMoveToRangeStart
        | CtBody.CustomXmlMoveToRangeEnd
        | CtBody.Ins
        | CtBody.Del
        | CtBody.MoveFrom
        | CtBody.MoveTo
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
                    "type": CtTbl,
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
                    "type": ForwardRef("CtBody.BookmarkEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeStart",
                    "type": ForwardRef("CtBody.MoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFromRangeEnd",
                    "type": ForwardRef("CtBody.MoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeStart",
                    "type": ForwardRef("CtBody.MoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveToRangeEnd",
                    "type": ForwardRef("CtBody.MoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeStart",
                    "type": ForwardRef("CtBody.CommentRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "commentRangeEnd",
                    "type": ForwardRef("CtBody.CommentRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeStart",
                    "type": ForwardRef("CtBody.CustomXmlInsRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlInsRangeEnd",
                    "type": ForwardRef("CtBody.CustomXmlInsRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeStart",
                    "type": ForwardRef("CtBody.CustomXmlDelRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlDelRangeEnd",
                    "type": ForwardRef("CtBody.CustomXmlDelRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeStart",
                    "type": ForwardRef("CtBody.CustomXmlMoveFromRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveFromRangeEnd",
                    "type": ForwardRef("CtBody.CustomXmlMoveFromRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeStart",
                    "type": ForwardRef("CtBody.CustomXmlMoveToRangeStart"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "customXmlMoveToRangeEnd",
                    "type": ForwardRef("CtBody.CustomXmlMoveToRangeEnd"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ins",
                    "type": ForwardRef("CtBody.Ins"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "del",
                    "type": ForwardRef("CtBody.Del"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveFrom",
                    "type": ForwardRef("CtBody.MoveFrom"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": ForwardRef("CtBody.MoveTo"),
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
    sect_pr: CtSectPr | None = field(
        default=None,
        metadata={
            "name": "sectPr",
            "type": "Element",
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
