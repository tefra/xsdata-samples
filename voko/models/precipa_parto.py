from __future__ import annotations

from dataclasses import dataclass, field

from voko.models.art import Art
from voko.models.parto import Parto
from voko.models.sekcio import Sekcio


@dataclass(kw_only=True)
class PrecipaParto:
    class Meta:
        name = "precipa-parto"

    parto_or_sekcio_or_art: list[Parto | Sekcio | Art] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "parto",
                    "type": Parto,
                },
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
