from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class FilterType:
    negate: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
