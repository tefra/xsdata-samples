from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.bend_accelerate import BendAccelerate
from musicxml.models.bend_alter import BendAlter
from musicxml.models.bend_shape import BendShape
from musicxml.models.pre_bend import PreBend
from musicxml.models.release import Release
from musicxml.models.with_bar import WithBar


@dataclass(kw_only=True)
class Bend:
    class Meta:
        name = "bend"

    shape: BendShape | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    last_beat: str | None = field(
        default=None,
        metadata={
            "name": "last-beat",
            "type": "Attribute",
        },
    )
    first_beat: str | None = field(
        default=None,
        metadata={
            "name": "first-beat",
            "type": "Attribute",
        },
    )
    beats: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    accelerate: BendAccelerate | None = field(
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
    bend_alter: BendAlter = field(
        metadata={
            "name": "bend-alter",
            "type": "Element",
        }
    )
    pre_bend_or_release: PreBend | Release | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "pre-bend",
                    "type": PreBend,
                },
                {
                    "name": "release",
                    "type": Release,
                },
            ),
        },
    )
    with_bar: WithBar | None = field(
        default=None,
        metadata={
            "name": "with-bar",
            "type": "Element",
        },
    )
