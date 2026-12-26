from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.actual_notes import ActualNotes
from musicxml.models.metronome_tuplet_bracket import MetronomeTupletBracket
from musicxml.models.metronome_tuplet_show_number import (
    MetronomeTupletShowNumber,
)
from musicxml.models.metronome_tuplet_type import MetronomeTupletType
from musicxml.models.normal_dot import NormalDot
from musicxml.models.normal_notes import NormalNotes
from musicxml.models.normal_type import NormalType


@dataclass(kw_only=True)
class MetronomeTuplet:
    class Meta:
        name = "metronome-tuplet"

    type_value: MetronomeTupletType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    show_number: MetronomeTupletShowNumber | None = field(
        default=None,
        metadata={
            "name": "show-number",
            "type": "Attribute",
        },
    )
    bracket: MetronomeTupletBracket | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    actual_notes: ActualNotes = field(
        metadata={
            "name": "actual-notes",
            "type": "Element",
        }
    )
    normal_notes: NormalNotes = field(
        metadata={
            "name": "normal-notes",
            "type": "Element",
        }
    )
    normal_type: NormalType | None = field(
        default=None,
        metadata={
            "name": "normal-type",
            "type": "Element",
        },
    )
    normal_dot: list[NormalDot] = field(
        default_factory=list,
        metadata={
            "name": "normal-dot",
            "type": "Element",
        },
    )
