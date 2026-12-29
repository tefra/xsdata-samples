from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class Uritype:
    """
    - DictionaryEntryName: URI. Type
    - Version: 2.00
    - Definition: A particular URI conforming to RFC3689.
    - PrimitiveType: URI
    """

    class Meta:
        name = "URIType"

    value: str = field()
