from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .uic_product_characteristic_enumeration import (
    UicProductCharacteristicEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UicProductCharacteristicList:
    """
    List of UIC Product Characteristics UIC 7139 Code list.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: Sequence[UicProductCharacteristicEnumeration] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
