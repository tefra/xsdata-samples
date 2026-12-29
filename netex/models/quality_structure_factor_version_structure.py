from __future__ import annotations

from dataclasses import dataclass, field

from .priceable_object_version_structure import (
    FareStructureFactorVersionStructure,
)
from .quality_structure_factor_prices_rel_structure import (
    QualityStructureFactorPricesRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class QualityStructureFactorVersionStructure(
    FareStructureFactorVersionStructure
):
    """
    Type for QUALITY STRUCTURE FACTOR.

    Attributes:
        value: Value associated with QUALITY STRUCTURE FACTOR.
        prices: PRICEs for QUALITY STRUCTURE FACTOR.
    """

    class Meta:
        name = "QualityStructureFactor_VersionStructure"

    value: object | None = field(
        default=None,
        metadata={
            "name": "Value",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: QualityStructureFactorPricesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
