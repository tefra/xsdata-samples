from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.cancel import Cancel
from musicxml.models.fifths import Fifths
from musicxml.models.key_accidental import KeyAccidental
from musicxml.models.key_alter import KeyAlter
from musicxml.models.key_octave import KeyOctave
from musicxml.models.key_print_object import KeyPrintObject
from musicxml.models.key_step import KeyStep
from musicxml.models.mode import Mode


@dataclass(kw_only=True)
class Key:
    class Meta:
        name = "key"

    number: str | None = field(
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
    print_object: KeyPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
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
    choice: list[
        Cancel | Fifths | Mode | KeyStep | KeyAlter | KeyAccidental
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "cancel",
                    "type": Cancel,
                },
                {
                    "name": "fifths",
                    "type": Fifths,
                },
                {
                    "name": "mode",
                    "type": Mode,
                },
                {
                    "name": "key-step",
                    "type": KeyStep,
                },
                {
                    "name": "key-alter",
                    "type": KeyAlter,
                },
                {
                    "name": "key-accidental",
                    "type": KeyAccidental,
                },
            ),
        },
    )
    key_octave: list[KeyOctave] = field(
        default_factory=list,
        metadata={
            "name": "key-octave",
            "type": "Element",
        },
    )
