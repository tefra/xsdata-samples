from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class BinaryType:
    class Meta:
        name = "Binary_Type"

    value: str = field()
    src: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
