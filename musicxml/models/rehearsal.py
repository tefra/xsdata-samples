from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.rehearsal_dir import RehearsalDir
from musicxml.models.rehearsal_enclosure import RehearsalEnclosure
from musicxml.models.rehearsal_halign import RehearsalHalign
from musicxml.models.rehearsal_justify import RehearsalJustify
from musicxml.models.rehearsal_line_through import RehearsalLineThrough
from musicxml.models.rehearsal_overline import RehearsalOverline
from musicxml.models.rehearsal_space import RehearsalSpace
from musicxml.models.rehearsal_underline import RehearsalUnderline
from musicxml.models.rehearsal_valign import RehearsalValign


@dataclass(kw_only=True)
class Rehearsal:
    class Meta:
        name = "rehearsal"

    justify: RehearsalJustify | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    enclosure: RehearsalEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: RehearsalDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    space: RehearsalSpace | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    line_height: str | None = field(
        default=None,
        metadata={
            "name": "line-height",
            "type": "Attribute",
        },
    )
    letter_spacing: str | None = field(
        default=None,
        metadata={
            "name": "letter-spacing",
            "type": "Attribute",
        },
    )
    rotation: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    line_through: RehearsalLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: RehearsalOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: RehearsalUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: RehearsalValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: RehearsalHalign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    font_weight: str | None = field(
        default=None,
        metadata={
            "name": "font-weight",
            "type": "Attribute",
        },
    )
    font_size: str | None = field(
        default=None,
        metadata={
            "name": "font-size",
            "type": "Attribute",
        },
    )
    font_style: str | None = field(
        default=None,
        metadata={
            "name": "font-style",
            "type": "Attribute",
        },
    )
    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    value: str = field()
