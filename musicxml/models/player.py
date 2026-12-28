from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.player_name import PlayerName


@dataclass(kw_only=True)
class Player:
    class Meta:
        name = "player"

    id: str = field(
        metadata={
            "type": "Attribute",
            "id": True,
        }
    )
    player_name: PlayerName = field(
        metadata={
            "name": "player-name",
            "type": "Element",
        }
    )
