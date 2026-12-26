from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.except_voice import ExceptVoice
from musicxml.models.slash_dot import SlashDot
from musicxml.models.slash_type_1 import SlashType1
from musicxml.models.slash_type_2 import SlashType2
from musicxml.models.slash_use_dots import SlashUseDots
from musicxml.models.slash_use_stems import SlashUseStems


@dataclass(kw_only=True)
class Slash:
    class Meta:
        name = "slash"

    type_value: SlashType2 = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    use_stems: SlashUseStems | None = field(
        default=None,
        metadata={
            "name": "use-stems",
            "type": "Attribute",
        },
    )
    use_dots: SlashUseDots | None = field(
        default=None,
        metadata={
            "name": "use-dots",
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
