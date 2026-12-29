from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_comment_pr import CtCommentPr
from ooxml.models.ct_rst import CtRst

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtComment3:
    class Meta:
        name = "CT_Comment"

    text: CtRst = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    comment_pr: CtCommentPr | None = field(
        default=None,
        metadata={
            "name": "commentPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    author_id: int = field(
        metadata={
            "name": "authorId",
            "type": "Attribute",
        }
    )
    guid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        },
    )
    shape_id: int | None = field(
        default=None,
        metadata={
            "name": "shapeId",
            "type": "Attribute",
        },
    )
