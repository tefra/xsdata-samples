from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.bookmark import Bookmark
from musicxml.models.credit_image import CreditImage
from musicxml.models.credit_symbol import CreditSymbol
from musicxml.models.credit_type import CreditType
from musicxml.models.credit_words import CreditWords
from musicxml.models.link import Link


@dataclass(kw_only=True)
class Credit:
    class Meta:
        name = "credit"

    page: str | None = field(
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
    credit_type: list[CreditType] = field(
        default_factory=list,
        metadata={
            "name": "credit-type",
            "type": "Element",
        },
    )
    choice: list[
        Link | Bookmark | CreditImage | CreditWords | CreditSymbol
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "link",
                    "type": Link,
                },
                {
                    "name": "bookmark",
                    "type": Bookmark,
                },
                {
                    "name": "credit-image",
                    "type": CreditImage,
                },
                {
                    "name": "credit-words",
                    "type": CreditWords,
                },
                {
                    "name": "credit-symbol",
                    "type": CreditSymbol,
                },
            ),
            "min_occurs": 1,
        },
    )
