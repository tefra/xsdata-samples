from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.numeral_fifths import NumeralFifths
from musicxml.models.numeral_key_print_object import NumeralKeyPrintObject
from musicxml.models.numeral_mode import NumeralMode


@dataclass(kw_only=True)
class NumeralKey:
    class Meta:
        name = "numeral-key"

    print_object: NumeralKeyPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    numeral_fifths: NumeralFifths = field(
        metadata={
            "name": "numeral-fifths",
            "type": "Element",
        }
    )
    numeral_mode: NumeralMode = field(
        metadata={
            "name": "numeral-mode",
            "type": "Element",
        }
    )
