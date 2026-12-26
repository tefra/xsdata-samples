from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.encoder import Encoder
from musicxml.models.encoding_date import EncodingDate
from musicxml.models.encoding_description import EncodingDescription
from musicxml.models.software import Software
from musicxml.models.supports import Supports


@dataclass(kw_only=True)
class Encoding:
    class Meta:
        name = "encoding"

    choice: list[
        EncodingDate | Encoder | Software | EncodingDescription | Supports
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "encoding-date",
                    "type": EncodingDate,
                },
                {
                    "name": "encoder",
                    "type": Encoder,
                },
                {
                    "name": "software",
                    "type": Software,
                },
                {
                    "name": "encoding-description",
                    "type": EncodingDescription,
                },
                {
                    "name": "supports",
                    "type": Supports,
                },
            ),
        },
    )
