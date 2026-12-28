from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accordion_registration import AccordionRegistration
from musicxml.models.bracket import Bracket
from musicxml.models.coda import Coda
from musicxml.models.damp import Damp
from musicxml.models.damp_all import DampAll
from musicxml.models.dashes import Dashes
from musicxml.models.dynamics import Dynamics
from musicxml.models.eyeglasses import Eyeglasses
from musicxml.models.harp_pedals import HarpPedals
from musicxml.models.image import Image
from musicxml.models.metronome import Metronome
from musicxml.models.octave_shift import OctaveShift
from musicxml.models.other_direction import OtherDirection
from musicxml.models.pedal import Pedal
from musicxml.models.percussion import Percussion
from musicxml.models.principal_voice import PrincipalVoice
from musicxml.models.rehearsal import Rehearsal
from musicxml.models.scordatura import Scordatura
from musicxml.models.segno import Segno
from musicxml.models.staff_divide import StaffDivide
from musicxml.models.string_mute import StringMute
from musicxml.models.symbol import Symbol
from musicxml.models.wedge import Wedge
from musicxml.models.words import Words


@dataclass(kw_only=True)
class DirectionType:
    class Meta:
        name = "direction-type"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    choice: list[
        Rehearsal
        | Segno
        | Coda
        | Words
        | Symbol
        | Wedge
        | Dynamics
        | Dashes
        | Bracket
        | Pedal
        | Metronome
        | OctaveShift
        | HarpPedals
        | Damp
        | DampAll
        | Eyeglasses
        | StringMute
        | Scordatura
        | Image
        | PrincipalVoice
        | Percussion
        | AccordionRegistration
        | StaffDivide
        | OtherDirection
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "rehearsal",
                    "type": Rehearsal,
                },
                {
                    "name": "segno",
                    "type": Segno,
                },
                {
                    "name": "coda",
                    "type": Coda,
                },
                {
                    "name": "words",
                    "type": Words,
                },
                {
                    "name": "symbol",
                    "type": Symbol,
                },
                {
                    "name": "wedge",
                    "type": Wedge,
                },
                {
                    "name": "dynamics",
                    "type": Dynamics,
                },
                {
                    "name": "dashes",
                    "type": Dashes,
                },
                {
                    "name": "bracket",
                    "type": Bracket,
                },
                {
                    "name": "pedal",
                    "type": Pedal,
                },
                {
                    "name": "metronome",
                    "type": Metronome,
                },
                {
                    "name": "octave-shift",
                    "type": OctaveShift,
                },
                {
                    "name": "harp-pedals",
                    "type": HarpPedals,
                },
                {
                    "name": "damp",
                    "type": Damp,
                },
                {
                    "name": "damp-all",
                    "type": DampAll,
                },
                {
                    "name": "eyeglasses",
                    "type": Eyeglasses,
                },
                {
                    "name": "string-mute",
                    "type": StringMute,
                },
                {
                    "name": "scordatura",
                    "type": Scordatura,
                },
                {
                    "name": "image",
                    "type": Image,
                },
                {
                    "name": "principal-voice",
                    "type": PrincipalVoice,
                },
                {
                    "name": "percussion",
                    "type": Percussion,
                },
                {
                    "name": "accordion-registration",
                    "type": AccordionRegistration,
                },
                {
                    "name": "staff-divide",
                    "type": StaffDivide,
                },
                {
                    "name": "other-direction",
                    "type": OtherDirection,
                },
            ),
            "min_occurs": 1,
        },
    )
