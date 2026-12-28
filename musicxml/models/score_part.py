from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.group import Group
from musicxml.models.identification import Identification
from musicxml.models.midi_device import MidiDevice
from musicxml.models.midi_instrument import MidiInstrument
from musicxml.models.part_abbreviation import PartAbbreviation
from musicxml.models.part_abbreviation_display import PartAbbreviationDisplay
from musicxml.models.part_link import PartLink
from musicxml.models.part_name import PartName
from musicxml.models.part_name_display import PartNameDisplay
from musicxml.models.player import Player
from musicxml.models.score_instrument import ScoreInstrument


@dataclass(kw_only=True)
class ScorePart:
    class Meta:
        name = "score-part"

    id: str = field(
        metadata={
            "type": "Attribute",
            "id": True,
        }
    )
    identification: Identification | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    part_link: list[PartLink] = field(
        default_factory=list,
        metadata={
            "name": "part-link",
            "type": "Element",
        },
    )
    part_name: PartName = field(
        metadata={
            "name": "part-name",
            "type": "Element",
        }
    )
    part_name_display: PartNameDisplay | None = field(
        default=None,
        metadata={
            "name": "part-name-display",
            "type": "Element",
        },
    )
    part_abbreviation: PartAbbreviation | None = field(
        default=None,
        metadata={
            "name": "part-abbreviation",
            "type": "Element",
        },
    )
    part_abbreviation_display: PartAbbreviationDisplay | None = field(
        default=None,
        metadata={
            "name": "part-abbreviation-display",
            "type": "Element",
        },
    )
    group: list[Group] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    score_instrument: list[ScoreInstrument] = field(
        default_factory=list,
        metadata={
            "name": "score-instrument",
            "type": "Element",
        },
    )
    player: list[Player] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    midi_device_or_midi_instrument: list[MidiDevice | MidiInstrument] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "midi-device",
                    "type": MidiDevice,
                },
                {
                    "name": "midi-instrument",
                    "type": MidiInstrument,
                },
            ),
        },
    )
