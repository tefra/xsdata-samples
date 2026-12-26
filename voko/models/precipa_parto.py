from __future__ import annotations

from dataclasses import dataclass, field

from voko.models.art import Art
from voko.models.parto import Parto
from voko.models.sekcio import Sekcio


@dataclass(kw_only=True)
class PrecipaParto:
    class Meta:
        name = "precipa-parto"

    parto: list[Parto] = field(
        default_factory=list,
        metadata={
            "type": "Element",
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
