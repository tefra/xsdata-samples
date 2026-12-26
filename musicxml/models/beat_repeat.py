from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beat_repeat_type import BeatRepeatType
from musicxml.models.beat_repeat_use_dots import BeatRepeatUseDots
from musicxml.models.except_voice import ExceptVoice
from musicxml.models.slash_dot import SlashDot
from musicxml.models.slash_type_1 import SlashType1


@dataclass(kw_only=True)
class BeatRepeat:
    class Meta:
        name = "beat-repeat"

    type_value: BeatRepeatType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    use_dots: BeatRepeatUseDots | None = field(
        default=None,
        metadata={
            "name": "use-dots",
            "type": "Attribute",
        },
    )
    slashes: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    slash_type: SlashType1 | None = field(
        default=None,
        metadata={
            "name": "slash-type",
            "type": "Element",
        },
    )
    slash_dot: list[SlashDot] = field(
        default_factory=list,
        metadata={
            "name": "slash-dot",
            "type": "Element",
        },
    )
    except_voice: list[ExceptVoice] = field(
        default_factory=list,
        metadata={
            "name": "except-voice",
            "type": "Element",
        },
    )
