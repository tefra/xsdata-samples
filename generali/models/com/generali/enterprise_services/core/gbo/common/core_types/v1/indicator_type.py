from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class IndicatorType:
    """
    - UniqueID: UDT0000012
    - Acronym: UDT
    - DictionaryEntryName: Indicator. Type
    - Version: 2.01
    - Definition: A list of two mutually exclusive Boolean values that
      express the only possible states of a Property.
    - PrimitiveType: boolean
    """

    value: bool = field()
