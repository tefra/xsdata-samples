from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.arrow import Arrow
from musicxml.models.bend import Bend
from musicxml.models.brass_bend import BrassBend
from musicxml.models.double_tongue import DoubleTongue
from musicxml.models.down_bow import DownBow
from musicxml.models.fingering import Fingering
from musicxml.models.fingernails import Fingernails
from musicxml.models.flip import Flip
from musicxml.models.fret import Fret
from musicxml.models.golpe import Golpe
from musicxml.models.half_muted import HalfMuted
from musicxml.models.hammer_on import HammerOn
from musicxml.models.handbell import Handbell
from musicxml.models.harmon_mute import HarmonMute
from musicxml.models.harmonic import Harmonic
from musicxml.models.heel import Heel
from musicxml.models.hole import Hole
from musicxml.models.open import Open
from musicxml.models.open_string import OpenString
from musicxml.models.other_technical import OtherTechnical
from musicxml.models.pluck import Pluck
from musicxml.models.pull_off import PullOff
from musicxml.models.smear import Smear
from musicxml.models.snap_pizzicato import SnapPizzicato
from musicxml.models.stopped import Stopped
from musicxml.models.string import String
from musicxml.models.tap import Tap
from musicxml.models.thumb_position import ThumbPosition
from musicxml.models.toe import Toe
from musicxml.models.triple_tongue import TripleTongue
from musicxml.models.up_bow import UpBow


@dataclass(kw_only=True)
class Technical:
    class Meta:
        name = "technical"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    choice: list[
        UpBow
        | DownBow
        | Harmonic
        | OpenString
        | ThumbPosition
        | Fingering
        | Pluck
        | DoubleTongue
        | TripleTongue
        | Stopped
        | SnapPizzicato
        | Fret
        | String
        | HammerOn
        | PullOff
        | Bend
        | Tap
        | Heel
        | Toe
        | Fingernails
        | Hole
        | Arrow
        | Handbell
        | BrassBend
        | Flip
        | Smear
        | Open
        | HalfMuted
        | HarmonMute
        | Golpe
        | OtherTechnical
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "up-bow",
                    "type": UpBow,
                },
                {
                    "name": "down-bow",
                    "type": DownBow,
                },
                {
                    "name": "harmonic",
                    "type": Harmonic,
                },
                {
                    "name": "open-string",
                    "type": OpenString,
                },
                {
                    "name": "thumb-position",
                    "type": ThumbPosition,
                },
                {
                    "name": "fingering",
                    "type": Fingering,
                },
                {
                    "name": "pluck",
                    "type": Pluck,
                },
                {
                    "name": "double-tongue",
                    "type": DoubleTongue,
                },
                {
                    "name": "triple-tongue",
                    "type": TripleTongue,
                },
                {
                    "name": "stopped",
                    "type": Stopped,
                },
                {
                    "name": "snap-pizzicato",
                    "type": SnapPizzicato,
                },
                {
                    "name": "fret",
                    "type": Fret,
                },
                {
                    "name": "string",
                    "type": String,
                },
                {
                    "name": "hammer-on",
                    "type": HammerOn,
                },
                {
                    "name": "pull-off",
                    "type": PullOff,
                },
                {
                    "name": "bend",
                    "type": Bend,
                },
                {
                    "name": "tap",
                    "type": Tap,
                },
                {
                    "name": "heel",
                    "type": Heel,
                },
                {
                    "name": "toe",
                    "type": Toe,
                },
                {
                    "name": "fingernails",
                    "type": Fingernails,
                },
                {
                    "name": "hole",
                    "type": Hole,
                },
                {
                    "name": "arrow",
                    "type": Arrow,
                },
                {
                    "name": "handbell",
                    "type": Handbell,
                },
                {
                    "name": "brass-bend",
                    "type": BrassBend,
                },
                {
                    "name": "flip",
                    "type": Flip,
                },
                {
                    "name": "smear",
                    "type": Smear,
                },
                {
                    "name": "open",
                    "type": Open,
                },
                {
                    "name": "half-muted",
                    "type": HalfMuted,
                },
                {
                    "name": "harmon-mute",
                    "type": HarmonMute,
                },
                {
                    "name": "golpe",
                    "type": Golpe,
                },
                {
                    "name": "other-technical",
                    "type": OtherTechnical,
                },
            ),
        },
    )
