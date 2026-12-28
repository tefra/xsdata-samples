from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.ipa import Ipa
from musicxml.models.mute import Mute
from musicxml.models.other_play import OtherPlay
from musicxml.models.semi_pitched import SemiPitched


@dataclass(kw_only=True)
class Play:
    class Meta:
        name = "play"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
    choice: list[Ipa | Mute | SemiPitched | OtherPlay] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ipa",
                    "type": Ipa,
                },
                {
                    "name": "mute",
                    "type": Mute,
                },
                {
                    "name": "semi-pitched",
                    "type": SemiPitched,
                },
                {
                    "name": "other-play",
                    "type": OtherPlay,
                },
            ),
        },
    )
