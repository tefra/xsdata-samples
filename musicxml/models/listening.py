from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.offset import Offset
from musicxml.models.other_listening import OtherListening
from musicxml.models.sync import Sync


@dataclass(kw_only=True)
class Listening:
    class Meta:
        name = "listening"

    sync_or_other_listening: list[Sync | OtherListening] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sync",
                    "type": Sync,
                },
                {
                    "name": "other-listening",
                    "type": OtherListening,
                },
            ),
            "min_occurs": 1,
        },
    )
    offset: Offset | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
