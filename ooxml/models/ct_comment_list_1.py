from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_comment_2 import CtComment2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCommentList1:
    class Meta:
        name = "CT_CommentList"

    cm: list[CtComment2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
