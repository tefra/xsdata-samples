from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beat_repeat import BeatRepeat
from musicxml.models.measure_repeat import MeasureRepeat
from musicxml.models.multiple_rest import MultipleRest
from musicxml.models.slash import Slash


@dataclass(kw_only=True)
class MeasureStyle:
    class Meta:
        name = "measure-style"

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
    choice: MultipleRest | MeasureRepeat | BeatRepeat | Slash = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "multiple-rest",
                    "type": MultipleRest,
                },
                {
                    "name": "measure-repeat",
                    "type": MeasureRepeat,
                },
                {
                    "name": "beat-repeat",
                    "type": BeatRepeat,
                },
                {
                    "name": "slash",
                    "type": Slash,
                },
            ),
        }
    )
