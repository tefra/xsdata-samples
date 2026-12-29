from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_comment_3 import CtComment3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCommentList2:
    class Meta:
        name = "CT_CommentList"

    comment: list[CtComment3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
