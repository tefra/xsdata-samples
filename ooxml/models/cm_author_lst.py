from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_comment_author_list import CtCommentAuthorList

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CmAuthorLst(CtCommentAuthorList):
    class Meta:
        name = "cmAuthorLst"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
