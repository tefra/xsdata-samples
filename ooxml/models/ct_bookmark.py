from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_bookmark_range import CtBookmarkRange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtBookmark(CtBookmarkRange):
    class Meta:
        name = "CT_Bookmark"

    name: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
