from __future__ import annotations

from dataclasses import dataclass, field

from voko.models.art import Art
from voko.models.sekcio import Sekcio


@dataclass(kw_only=True)
class Parto:
    class Meta:
        name = "parto"

    lng: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sekcio_or_art: list[Sekcio | Art] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sekcio",
                    "type": Sekcio,
                },
                {
                    "name": "art",
                    "type": Art,
                },
            ),
            "min_occurs": 1,
        },
    )
