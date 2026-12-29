from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class NumericType:
    """
    - UniqueID: UNDT000008
    - Acronym: CCT
    - DictionaryEntryName: Numeric. Type
    - Version: 2.01
    - Definition: Numeric information that is assigned or is determined by
      calculation, counting, or sequencing. It does not require a unit of
      quantity or unit of measure.
    - PrimaryRepresentationTerm: Numeric
    - PrimitiveType: decimal
    """

    value: Decimal = field()
