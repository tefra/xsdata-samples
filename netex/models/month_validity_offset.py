from __future__ import annotations

from dataclasses import dataclass, field

from .month_validity_offset_versioned_structure import (
    MonthValidityOffsetVersionedStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MonthValidityOffset(MonthValidityOffsetVersionedStructure):
    """
    Days before (negative) or after (positive) the start of the month that
    a product with a calendar period driven activation becomes valid.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
