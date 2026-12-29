from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class PercentType:
    """
    - DictionaryEntryName: Percent. Type
    - Version: 2.00
    - Definition: A particular percentage, a ratio of two measures.
    - PrimitiveType: URI
    """

    value: Decimal = field()
