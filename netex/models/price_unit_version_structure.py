from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PriceUnitVersionStructure(TypeOfValueVersionStructure):
    """
    Type for PRICE UNIT.

    Attributes:
        precision: Precision to use for units.
    """

    class Meta:
        name = "PriceUnit_VersionStructure"

    precision: int | None = field(
        default=None,
        metadata={
            "name": "Precision",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
