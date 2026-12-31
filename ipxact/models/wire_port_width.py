from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.unsigned_positive_int_expression import (
    UnsignedPositiveIntExpression,
)

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class WirePortWidth(UnsignedPositiveIntExpression):
    """
    :ivar all_bits: false: mapping is optional, any number of bits can
        be mapped. true: mapping is required the full width is supposed
        to be mapped.
    """

    class Meta:
        global_type = False

    all_bits: bool = field(
        default=False,
        metadata={
            "name": "allBits",
            "type": "Attribute",
        },
    )
