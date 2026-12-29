from __future__ import annotations

from dataclasses import dataclass, field

from .quality_structure_factor_version_structure import (
    QualityStructureFactorVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareQuotaFactorVersionStructure(QualityStructureFactorVersionStructure):
    """
    Type for FARE QUOTA FACTOR.

    Attributes:
        number_of_units: Number of units available of product at a given
            price.
    """

    class Meta:
        name = "FareQuotaFactor_VersionStructure"

    number_of_units: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfUnits",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
