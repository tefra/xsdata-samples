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
    sekcio: list[Sekcio] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    art: list[Art] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
