from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class LyricLanguage:
    class Meta:
        name = "lyric-language"

    number: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lang: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        }
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
