from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_driver_permit_value_structure import (
    TypeOfDriverPermitValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDriverPermit(TypeOfDriverPermitValueStructure):
    """
    A type of driving license (e.g.
    https://en.wikipedia.org/wiki/European_driving_licence ). +v2.0.

    Attributes:
        id: Identifier of TYPE OF DRIVER PERMIT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
