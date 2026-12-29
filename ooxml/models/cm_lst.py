from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_comment_list_1 import CtCommentList1

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CmLst(CtCommentList1):
    class Meta:
        name = "cmLst"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
