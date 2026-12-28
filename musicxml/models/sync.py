from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.sync_type import SyncType


@dataclass(kw_only=True)
class Sync:
    class Meta:
        name = "sync"

    type_value: SyncType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    time_only: str | None = field(
        default=None,
        metadata={
            "name": "time-only",
            "type": "Attribute",
        },
    )
    player: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
    latency: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
