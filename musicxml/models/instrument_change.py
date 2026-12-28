from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.ensemble import Ensemble
from musicxml.models.instrument_sound import InstrumentSound
from musicxml.models.solo import Solo
from musicxml.models.virtual_instrument import VirtualInstrument


@dataclass(kw_only=True)
class InstrumentChange:
    class Meta:
        name = "instrument-change"

    id: str = field(
        metadata={
            "type": "Attribute",
            "idref": True,
        }
    )
    instrument_sound: InstrumentSound | None = field(
        default=None,
        metadata={
            "name": "instrument-sound",
            "type": "Element",
        },
    )
    solo_or_ensemble: Solo | Ensemble | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "solo",
                    "type": Solo,
                },
                {
                    "name": "ensemble",
                    "type": Ensemble,
                },
            ),
        },
    )
    virtual_instrument: VirtualInstrument | None = field(
        default=None,
        metadata={
            "name": "virtual-instrument",
            "type": "Element",
        },
    )
