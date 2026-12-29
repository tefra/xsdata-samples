from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_comment_author import CtCommentAuthor

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCommentAuthorList:
    class Meta:
        name = "CT_CommentAuthorList"

    cm_author: list[CtCommentAuthor] = field(
        default_factory=list,
        metadata={
            "name": "cmAuthor",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
