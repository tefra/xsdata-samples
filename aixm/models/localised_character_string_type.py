from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class LocalisedCharacterStringType:
    class Meta:
        name = "LocalisedCharacterString_Type"

    value: str = field()
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    locale: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
