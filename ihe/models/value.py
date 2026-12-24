from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class Value:
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"

    value: str = field(
        metadata={
            "max_length": 256,
        }
    )
