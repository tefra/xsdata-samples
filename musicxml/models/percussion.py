from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beater import Beater
from musicxml.models.effect import Effect
from musicxml.models.glass import Glass
from musicxml.models.membrane import Membrane
from musicxml.models.metal import Metal
from musicxml.models.other_percussion import OtherPercussion
from musicxml.models.percussion_enclosure import PercussionEnclosure
from musicxml.models.percussion_halign import PercussionHalign
from musicxml.models.percussion_valign import PercussionValign
from musicxml.models.pitched import Pitched
from musicxml.models.stick import Stick
from musicxml.models.stick_location import StickLocation
from musicxml.models.timpani import Timpani
from musicxml.models.wood import Wood


@dataclass(kw_only=True)
class Percussion:
    class Meta:
        name = "percussion"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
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
    enclosure: PercussionEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: PercussionValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: PercussionHalign | None = field(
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
    choice: (
        Glass
        | Metal
        | Wood
        | Pitched
        | Membrane
        | Effect
        | Timpani
        | Beater
        | Stick
        | StickLocation
        | OtherPercussion
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "glass",
                    "type": Glass,
                },
                {
                    "name": "metal",
                    "type": Metal,
                },
                {
                    "name": "wood",
                    "type": Wood,
                },
                {
                    "name": "pitched",
                    "type": Pitched,
                },
                {
                    "name": "membrane",
                    "type": Membrane,
                },
                {
                    "name": "effect",
                    "type": Effect,
                },
                {
                    "name": "timpani",
                    "type": Timpani,
                },
                {
                    "name": "beater",
                    "type": Beater,
                },
                {
                    "name": "stick",
                    "type": Stick,
                },
                {
                    "name": "stick-location",
                    "type": StickLocation,
                },
                {
                    "name": "other-percussion",
                    "type": OtherPercussion,
                },
            ),
        }
    )
