from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.instrument_change import InstrumentChange
from musicxml.models.midi_device import MidiDevice
from musicxml.models.midi_instrument import MidiInstrument
from musicxml.models.offset import Offset
from musicxml.models.play import Play
from musicxml.models.sound_dacapo import SoundDacapo
from musicxml.models.sound_forward_repeat import SoundForwardRepeat
from musicxml.models.sound_pizzicato import SoundPizzicato
from musicxml.models.swing import Swing


@dataclass(kw_only=True)
class Sound:
    class Meta:
        name = "sound"

    tempo: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    sostenuto_pedal: str | None = field(
        default=None,
        metadata={
            "name": "sostenuto-pedal",
            "type": "Attribute",
        },
    )
    soft_pedal: str | None = field(
        default=None,
        metadata={
            "name": "soft-pedal",
            "type": "Attribute",
        },
    )
    damper_pedal: str | None = field(
        default=None,
        metadata={
            "name": "damper-pedal",
            "type": "Attribute",
        },
    )
    elevation: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    pan: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    pizzicato: SoundPizzicato | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    time_only: str | None = field(
        default=None,
        metadata={
            "name": "time-only",
            "type": "Attribute",
        },
    )
    fine: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    forward_repeat: SoundForwardRepeat | None = field(
        default=None,
        metadata={
            "name": "forward-repeat",
            "type": "Attribute",
        },
    )
    divisions: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    tocoda: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    coda: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dalsegno: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    segno: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dacapo: SoundDacapo | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dynamics: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    choice: list[InstrumentChange | MidiDevice | MidiInstrument | Play] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "instrument-change",
                        "type": InstrumentChange,
                    },
                    {
                        "name": "midi-device",
                        "type": MidiDevice,
                    },
                    {
                        "name": "midi-instrument",
                        "type": MidiInstrument,
                    },
                    {
                        "name": "play",
                        "type": Play,
                    },
                ),
            },
        )
    )
    swing: Swing | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    offset: Offset | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
