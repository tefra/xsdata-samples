from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_authors import CtAuthors
from ooxml.models.ct_comment_list_2 import CtCommentList2
from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtComments2:
    class Meta:
        name = "CT_Comments"

    authors: CtAuthors = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    comment_list: CtCommentList2 = field(
        metadata={
            "name": "commentList",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
