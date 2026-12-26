from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.numeral_alter import NumeralAlter
from musicxml.models.numeral_key import NumeralKey
from musicxml.models.numeral_root import NumeralRoot


@dataclass(kw_only=True)
class Numeral:
    class Meta:
        name = "numeral"

    numeral_root: NumeralRoot = field(
        metadata={
            "name": "numeral-root",
            "type": "Element",
        }
    )
    numeral_alter: NumeralAlter | None = field(
        default=None,
        metadata={
            "name": "numeral-alter",
            "type": "Element",
        },
    )
    numeral_key: NumeralKey | None = field(
        default=None,
        metadata={
            "name": "numeral-key",
            "type": "Element",
        },
    )
