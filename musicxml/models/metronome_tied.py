from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.metronome_tied_type import MetronomeTiedType


@dataclass(kw_only=True)
class MetronomeTied:
    class Meta:
        name = "metronome-tied"

    type_value: MetronomeTiedType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
