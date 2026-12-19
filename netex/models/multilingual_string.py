from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MultilingualString:
    value: str = field()
    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    text_id_type: str | None = field(
        default=None,
        metadata={
            "name": "textIdType",
            "type": "Attribute",
        },
    )
