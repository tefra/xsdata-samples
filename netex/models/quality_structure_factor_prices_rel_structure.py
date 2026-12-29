from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .cell_ref import CellRef
from .quality_structure_factor_price_ref import QualityStructureFactorPriceRef
from .quality_structure_factor_price_versioned_child_structure import (
    QualityStructureFactorPriceVersionedChildStructure,
)
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class QualityStructureFactorPricesRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of QUALITY STRUCTURE FACTOR PRICEs.
    """

    class Meta:
        name = "qualityStructureFactorPrices_RelStructure"

    quality_structure_factor_price_ref_or_quality_structure_factor_price_or_cell_ref: Sequence[
        QualityStructureFactorPriceRef
        | QualityStructureFactorPriceVersionedChildStructure
        | CellRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "QualityStructureFactorPriceRef",
                    "type": QualityStructureFactorPriceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "QualityStructureFactorPrice",
                    "type": QualityStructureFactorPriceVersionedChildStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CellRef",
                    "type": CellRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
