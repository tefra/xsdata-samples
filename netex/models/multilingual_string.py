from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .text_type import TextType

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MultilingualString:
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
    content: Sequence[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "Text",
                    "type": TextType,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
