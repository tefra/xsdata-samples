from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.ensemble import Ensemble
from musicxml.models.instrument_abbreviation import InstrumentAbbreviation
from musicxml.models.instrument_name import InstrumentName
from musicxml.models.instrument_sound import InstrumentSound
from musicxml.models.solo import Solo
from musicxml.models.virtual_instrument import VirtualInstrument


@dataclass(kw_only=True)
class ScoreInstrument:
    class Meta:
        name = "score-instrument"

    id: str = field(
        metadata={
            "type": "Attribute",
            "id": True,
        }
    )
    instrument_name: InstrumentName = field(
        metadata={
            "name": "instrument-name",
            "type": "Element",
        }
    )
    instrument_abbreviation: InstrumentAbbreviation | None = field(
        default=None,
        metadata={
            "name": "instrument-abbreviation",
            "type": "Element",
        },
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
