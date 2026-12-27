from __future__ import annotations

from dataclasses import dataclass, field

from voko.models.art import Art
from voko.models.epilogo import Epilogo
from voko.models.precipa_parto import PrecipaParto
from voko.models.prologo import Prologo


@dataclass(kw_only=True)
class Vortaro:
    class Meta:
        name = "vortaro"

    choice: list[Prologo | PrecipaParto | Epilogo | Art] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "prologo",
                    "type": Prologo,
                },
                {
                    "name": "precipa-parto",
                    "type": PrecipaParto,
                },
                {
                    "name": "epilogo",
                    "type": Epilogo,
                },
                {
                    "name": "art",
                    "type": Art,
                },
            ),
            "min_occurs": 1,
        },
    )
