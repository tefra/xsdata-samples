from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.elevation import Elevation
from musicxml.models.midi_bank import MidiBank
from musicxml.models.midi_channel import MidiChannel
from musicxml.models.midi_name import MidiName
from musicxml.models.midi_program import MidiProgram
from musicxml.models.midi_unpitched import MidiUnpitched
from musicxml.models.pan import Pan
from musicxml.models.volume import Volume


@dataclass(kw_only=True)
class MidiInstrument:
    class Meta:
        name = "midi-instrument"

    id: str = field(
        metadata={
            "type": "Attribute",
            "idref": True,
        }
    )
    midi_channel: MidiChannel | None = field(
        default=None,
        metadata={
            "name": "midi-channel",
            "type": "Element",
        },
    )
    midi_name: MidiName | None = field(
        default=None,
        metadata={
            "name": "midi-name",
            "type": "Element",
        },
    )
    midi_bank: MidiBank | None = field(
        default=None,
        metadata={
            "name": "midi-bank",
            "type": "Element",
        },
    )
    midi_program: MidiProgram | None = field(
        default=None,
        metadata={
            "name": "midi-program",
            "type": "Element",
        },
    )
    midi_unpitched: MidiUnpitched | None = field(
        default=None,
        metadata={
            "name": "midi-unpitched",
            "type": "Element",
        },
    )
    volume: Volume | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    pan: Pan | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    elevation: Elevation | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
