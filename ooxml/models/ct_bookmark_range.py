from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_markup_range import CtMarkupRange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtBookmarkRange(CtMarkupRange):
    class Meta:
        name = "CT_BookmarkRange"

    col_first: int | None = field(
        default=None,
        metadata={
            "name": "colFirst",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    col_last: int | None = field(
        default=None,
        metadata={
            "name": "colLast",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
