from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class NumberType:
    """
    - DictionaryEntryName: Number. Type
    - Version: 2.00
    - Definition: A particular whole number.
    - PrimitiveType: Integer
    """

    value: int = field()
