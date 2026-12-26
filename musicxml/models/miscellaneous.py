from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.miscellaneous_field import MiscellaneousField


@dataclass(kw_only=True)
class Miscellaneous:
    class Meta:
        name = "miscellaneous"

    miscellaneous_field: list[MiscellaneousField] = field(
        default_factory=list,
        metadata={
            "name": "miscellaneous-field",
            "type": "Element",
        },
    )
