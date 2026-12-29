from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_object_anchor import CtObjectAnchor
from ooxml.models.st_text_halign import StTextHalign
from ooxml.models.st_text_valign import StTextValign

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCommentPr:
    class Meta:
        name = "CT_CommentPr"

    anchor: CtObjectAnchor = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    locked: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    default_size: bool = field(
        default=True,
        metadata={
            "name": "defaultSize",
            "type": "Attribute",
        },
    )
    print: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    disabled: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    auto_fill: bool = field(
        default=True,
        metadata={
            "name": "autoFill",
            "type": "Attribute",
        },
    )
    auto_line: bool = field(
        default=True,
        metadata={
            "name": "autoLine",
            "type": "Attribute",
        },
    )
    alt_text: str | None = field(
        default=None,
        metadata={
            "name": "altText",
            "type": "Attribute",
        },
    )
    text_halign: StTextHalign = field(
        default=StTextHalign.LEFT,
        metadata={
            "name": "textHAlign",
            "type": "Attribute",
        },
    )
    text_valign: StTextValign = field(
        default=StTextValign.TOP,
        metadata={
            "name": "textVAlign",
            "type": "Attribute",
        },
    )
    lock_text: bool = field(
        default=True,
        metadata={
            "name": "lockText",
            "type": "Attribute",
        },
    )
    just_last_x: bool = field(
        default=False,
        metadata={
            "name": "justLastX",
            "type": "Attribute",
        },
    )
    auto_scale: bool = field(
        default=False,
        metadata={
            "name": "autoScale",
            "type": "Attribute",
        },
    )
